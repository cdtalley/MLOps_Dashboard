"""Tests for RAG document comparison system."""

import pytest
from rag_system import DocumentComparator, EmbeddingService, VectorStore


class TestEmbeddingService:
    """Tests for embedding service."""
    
    def test_embedding_service_init(self):
        """Test embedding service initialization."""
        service = EmbeddingService(use_azure=False)
        assert service is not None
    
    def test_embed_query(self):
        """Test query embedding."""
        service = EmbeddingService(use_azure=False)
        embedding = service.embed_query("test query")
        assert isinstance(embedding, list)
        assert len(embedding) > 0
    
    def test_embed_documents(self):
        """Test document embedding."""
        service = EmbeddingService(use_azure=False)
        embeddings = service.embed_documents(["doc1", "doc2"])
        assert len(embeddings) == 2
        assert all(isinstance(emb, list) for emb in embeddings)


class TestVectorStore:
    """Tests for vector store."""
    
    def test_vector_store_init(self):
        """Test vector store initialization."""
        service = EmbeddingService(use_azure=False)
        store = VectorStore(service)
        assert store is not None
    
    def test_add_documents(self):
        """Test adding documents to vector store."""
        from langchain_core.documents import Document
        
        service = EmbeddingService(use_azure=False)
        store = VectorStore(service)
        
        docs = [
            Document(page_content="Test document 1", metadata={"id": "1"}),
            Document(page_content="Test document 2", metadata={"id": "2"})
        ]
        
        ids = store.add_documents(docs)
        assert len(ids) == 2
    
    def test_similarity_search(self):
        """Test similarity search."""
        from langchain_core.documents import Document
        
        service = EmbeddingService(use_azure=False)
        store = VectorStore(service)
        
        docs = [
            Document(page_content="Machine learning is fascinating", metadata={"id": "1"}),
            Document(page_content="Python programming is useful", metadata={"id": "2"})
        ]
        
        store.add_documents(docs)
        results = store.similarity_search("artificial intelligence", k=1)
        assert len(results) > 0


class TestDocumentComparator:
    """Tests for document comparator."""
    
    def test_comparator_init(self):
        """Test document comparator initialization."""
        comparator = DocumentComparator(use_azure=False)
        assert comparator is not None
    
    def test_load_text_file(self, tmp_path):
        """Test loading text file."""
        test_file = tmp_path / "test.txt"
        test_file.write_text("This is a test document.")
        
        comparator = DocumentComparator(use_azure=False)
        content = comparator.load_document(str(test_file))
        assert "test document" in content.lower()
    
    def test_chunk_document(self):
        """Test document chunking."""
        comparator = DocumentComparator(use_azure=False)
        text = "This is a test. " * 100  # Create long text
        chunks = comparator.chunk_document(text)
        assert len(chunks) > 0

