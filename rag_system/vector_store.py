"""Vector store for document similarity search."""

import logging
from typing import List, Tuple, Optional
import numpy as np
from dataclasses import dataclass

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_core.vectorstores import VectorStoreRetriever

from .embedding_service import EmbeddingService

logger = logging.getLogger(__name__)


class VectorStore:
    """Vector store for semantic search over documents."""
    
    def __init__(
        self,
        embedding_service: EmbeddingService,
        persist_directory: Optional[str] = None
    ):
        self.embedding_service = embedding_service
        self.persist_directory = persist_directory
        self._faiss_store = None
        self._documents = []
    
    def add_documents(self, documents: List[Document]) -> List[str]:
        """Add documents to the vector store."""
        if not documents:
            return []
        
        self._documents.extend(documents)
        
        # Initialize or update FAISS store
        if self._faiss_store is None:
            self._faiss_store = FAISS.from_documents(
                documents,
                # Local mode: EmbeddingService is a LangChain Embeddings over SentenceTransformer
                self.embedding_service.azure_embeddings
                if self.embedding_service.use_azure
                else self.embedding_service,
            )
        else:
            self._faiss_store.add_documents(documents)
        
        logger.debug(f"Added {len(documents)} documents to vector store")
        return [doc.metadata.get("id", str(i)) for i, doc in enumerate(documents)]
    
    def similarity_search(
        self,
        query: str,
        k: int = 4,
        filter: Optional[dict] = None
    ) -> List[Document]:
        """Search for similar documents."""
        if self._faiss_store is None:
            logger.warning("Vector store is empty")
            return []
        
        try:
            results = self._faiss_store.similarity_search(
                query,
                k=k,
                filter=filter
            )
            return results
        except Exception as e:
            logger.error(f"Similarity search failed: {e}")
            return []
    
    def similarity_search_with_score(
        self,
        query: str,
        k: int = 4,
        score_threshold: float = 0.0,
        filter: Optional[dict] = None
    ) -> List[Tuple[Document, float]]:
        """Search with similarity scores."""
        if self._faiss_store is None:
            logger.warning("Vector store is empty")
            return []
        
        try:
            results = self._faiss_store.similarity_search_with_score(
                query,
                k=k,
                filter=filter
            )
            # Filter by threshold and convert distance to similarity
            # FAISS returns distance, we want similarity (higher is better)
            filtered_results = []
            for doc, distance in results:
                # Convert distance to similarity (1 / (1 + distance))
                similarity = 1 / (1 + distance)
                if similarity >= score_threshold:
                    filtered_results.append((doc, similarity))
            
            return filtered_results
        except Exception as e:
            logger.error(f"Similarity search with score failed: {e}")
            return []
    
    def save_local(self, path: str):
        """Save vector store to disk."""
        if self._faiss_store is not None:
            self._faiss_store.save_local(path)
            logger.info(f"Saved vector store to {path}")
    
    def load_local(self, path: str, embeddings):
        """Load vector store from disk."""
        try:
            self._faiss_store = FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)
            logger.info(f"Loaded vector store from {path}")
        except Exception as e:
            logger.error(f"Failed to load vector store: {e}")
            raise
    
    def as_retriever(self, **kwargs) -> VectorStoreRetriever:
        """Get a retriever interface."""
        if self._faiss_store is None:
            raise ValueError("Vector store is empty")
        return self._faiss_store.as_retriever(**kwargs)

