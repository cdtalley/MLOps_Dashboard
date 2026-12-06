"""Document comparison using RAG for contract vs invoice analysis."""

import logging
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import AzureOpenAIEmbeddings, AzureChatOpenAI
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from sentence_transformers import SentenceTransformer

from .embedding_service import EmbeddingService
from .vector_store import VectorStore

logger = logging.getLogger(__name__)


@dataclass
class ComparisonResult:
    """Result of document comparison."""
    similarity_score: float
    discrepancies: List[Dict[str, any]]
    matched_items: List[Dict[str, any]]
    summary: str


class DocumentComparator:
    """Compare documents using RAG-based semantic similarity."""
    
    def __init__(
        self,
        embedding_service: Optional[EmbeddingService] = None,
        vector_store: Optional[VectorStore] = None,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        use_azure: bool = True
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.use_azure = use_azure
        
        # Initialize embedding service
        if embedding_service is None:
            self.embedding_service = EmbeddingService(use_azure=use_azure)
        else:
            self.embedding_service = embedding_service
        
        # Initialize vector store
        if vector_store is None:
            self.vector_store = VectorStore(embedding_service=self.embedding_service)
        else:
            self.vector_store = vector_store
        
        # Text splitter for chunking
        # Strategy: Recursive splitter prioritizes paragraph breaks, then sentences
        # This preserves semantic meaning better than fixed-size chunks
        # Overlap prevents context loss at chunk boundaries (critical for RAG accuracy)
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        # LLM for analysis (lazy init)
        self._llm = None
    
    @property
    def llm(self):
        """Lazy initialization of LLM."""
        if self._llm is None:
            if self.use_azure:
                self._llm = AzureChatOpenAI(
                    azure_deployment="gpt-4",
                    temperature=0.0,
                    max_tokens=2000
                )
            else:
                from langchain_openai import ChatOpenAI
                self._llm = ChatOpenAI(model="gpt-4", temperature=0.0)
        return self._llm
    
    def load_document(self, file_path: str) -> str:
        """Load document from file path."""
        path = Path(file_path)
        suffix = path.suffix.lower()
        
        if suffix == ".pdf":
            return self._load_pdf(file_path)
        elif suffix in [".txt", ".md"]:
            return self._load_text(file_path)
        elif suffix in [".docx", ".doc"]:
            return self._load_docx(file_path)
        else:
            raise ValueError(f"Unsupported file type: {suffix}")
    
    def _load_pdf(self, file_path: str) -> str:
        """Load PDF file."""
        try:
            from pypdf import PdfReader
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            logger.error(f"Error loading PDF {file_path}: {e}")
            raise
    
    def _load_text(self, file_path: str) -> str:
        """Load text file."""
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    
    def _load_docx(self, file_path: str) -> str:
        """Load DOCX file."""
        try:
            from docx import Document
            doc = Document(file_path)
            return "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            logger.error(f"Error loading DOCX {file_path}: {e}")
            raise
    
    def chunk_document(self, text: str, metadata: Optional[Dict] = None) -> List[Document]:
        """Split document into chunks."""
        chunks = self.text_splitter.create_documents([text])
        if metadata:
            for chunk in chunks:
                chunk.metadata.update(metadata)
        return chunks
    
    def compare_documents(
        self,
        contract_path: str,
        invoice_path: str,
        threshold: float = 0.7
    ) -> ComparisonResult:
        """
        Compare contract and invoice documents.
        
        Args:
            contract_path: Path to contract document
            invoice_path: Path to invoice document
            threshold: Similarity threshold for matching
            
        Returns:
            ComparisonResult with discrepancies and matches
        """
        logger.info(f"Comparing documents: {contract_path} vs {invoice_path}")
        
        # Load documents
        contract_text = self.load_document(contract_path)
        invoice_text = self.load_document(invoice_path)
        
        # Chunk documents
        contract_chunks = self.chunk_document(
            contract_text,
            metadata={"doc_type": "contract", "source": contract_path}
        )
        invoice_chunks = self.chunk_document(
            invoice_text,
            metadata={"doc_type": "invoice", "source": invoice_path}
        )
        
        # Build vector stores
        logger.debug(f"Indexing {len(contract_chunks)} contract chunks")
        contract_store = VectorStore(self.embedding_service)
        contract_store.add_documents(contract_chunks)
        
        logger.debug(f"Indexing {len(invoice_chunks)} invoice chunks")
        invoice_store = VectorStore(self.embedding_service)
        invoice_store.add_documents(invoice_chunks)
        
        # Bidirectional similarity search:
        # 1. Check contract items against invoice (find missing invoice items)
        # 2. Check invoice items against contract (find unauthorized charges)
        # This ensures we catch all discrepancies, not just one direction
        matches, discrepancies = self._find_matches_and_discrepancies(
            contract_chunks,
            invoice_chunks,
            contract_store,
            invoice_store,
            threshold
        )
        
        # Generate summary using LLM
        summary = self._generate_summary(contract_text, invoice_text, discrepancies, matches)
        
        # Calculate overall similarity
        similarity_score = self._calculate_similarity_score(matches, discrepancies)
        
        return ComparisonResult(
            similarity_score=similarity_score,
            discrepancies=discrepancies,
            matched_items=matches,
            summary=summary
        )
    
    def _find_matches_and_discrepancies(
        self,
        contract_chunks: List[Document],
        invoice_chunks: List[Document],
        contract_store: VectorStore,
        invoice_store: VectorStore,
        threshold: float
    ) -> Tuple[List[Dict], List[Dict]]:
        """Find matching items and discrepancies between documents."""
        matches = []
        discrepancies = []
        
        # Check contract items against invoice
        for contract_chunk in contract_chunks:
            # Find similar invoice chunks
            similar_invoices = invoice_store.similarity_search_with_score(
                contract_chunk.page_content,
                k=3,
                score_threshold=threshold
            )
            
            if similar_invoices:
                best_match = similar_invoices[0]
                score = best_match[1]
                
                if score >= threshold:
                    matches.append({
                        "contract_text": contract_chunk.page_content[:200],
                        "invoice_text": best_match[0].page_content[:200],
                        "similarity": float(score),
                        "contract_metadata": contract_chunk.metadata
                    })
                else:
                    discrepancies.append({
                        "type": "contract_item_not_found",
                        "contract_text": contract_chunk.page_content[:200],
                        "best_match_score": float(score),
                        "contract_metadata": contract_chunk.metadata
                    })
            else:
                discrepancies.append({
                    "type": "contract_item_not_found",
                    "contract_text": contract_chunk.page_content[:200],
                    "contract_metadata": contract_chunk.metadata
                })
        
        # Check invoice items against contract (reverse check)
        for invoice_chunk in invoice_chunks:
            similar_contracts = contract_store.similarity_search_with_score(
                invoice_chunk.page_content,
                k=3,
                score_threshold=threshold
            )
            
            if not similar_contracts:
                discrepancies.append({
                    "type": "invoice_item_not_in_contract",
                    "invoice_text": invoice_chunk.page_content[:200],
                    "invoice_metadata": invoice_chunk.metadata
                })
        
        return matches, discrepancies
    
    def _calculate_similarity_score(
        self,
        matches: List[Dict],
        discrepancies: List[Dict]
    ) -> float:
        """Calculate overall similarity score."""
        total_items = len(matches) + len(discrepancies)
        if total_items == 0:
            return 0.0
        
        # Weighted score based on matches
        if matches:
            avg_match_score = sum(m["similarity"] for m in matches) / len(matches)
            match_ratio = len(matches) / total_items
            return avg_match_score * match_ratio
        else:
            return 0.0
    
    def _generate_summary(
        self,
        contract_text: str,
        invoice_text: str,
        discrepancies: List[Dict],
        matches: List[Dict]
    ) -> str:
        """Generate summary using LLM."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert document analyst. Analyze contract vs invoice comparison results."),
            ("human", """Analyze the following document comparison:

Contract excerpts: {contract_text}
Invoice excerpts: {invoice_text}

Found {num_matches} matching items and {num_discrepancies} discrepancies.

Provide a concise summary (2-3 sentences) highlighting:
1. Overall alignment between contract and invoice
2. Key discrepancies that need attention
3. Recommendations for review

Summary:""")
        ])
        
        try:
            chain = prompt | self.llm
            response = chain.invoke({
                "contract_text": contract_text[:2000],
                "invoice_text": invoice_text[:2000],
                "num_matches": len(matches),
                "num_discrepancies": len(discrepancies)
            })
            return response.content
        except Exception as e:
            logger.warning(f"LLM summary generation failed: {e}")
            return f"Found {len(matches)} matches and {len(discrepancies)} discrepancies. Manual review recommended."

