"""Embedding service for document vectorization."""

import logging
from typing import List, Optional
import numpy as np

from langchain_core.embeddings import Embeddings
from langchain_openai import AzureOpenAIEmbeddings
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)


class EmbeddingService(Embeddings):
    """Service for generating document embeddings."""
    
    def __init__(
        self,
        use_azure: bool = True,
        model_name: str = "text-embedding-ada-002",
        fallback_model: str = "all-MiniLM-L6-v2"
    ):
        self.use_azure = use_azure
        self.model_name = model_name
        self._azure_embeddings = None
        self._local_model = None
        
        # Initialize fallback model
        try:
            self._local_model = SentenceTransformer(fallback_model)
            logger.info(f"Initialized local embedding model: {fallback_model}")
        except Exception as e:
            logger.warning(f"Could not load local model: {e}")
    
    @property
    def azure_embeddings(self):
        """
        Lazy initialization of Azure embeddings.
        
        Design decision: Use @property to delay expensive initialization
        - Only creates connection if actually used
        - Reduces cold start time
        - Enables graceful fallback if Azure unavailable
        """
        if self._azure_embeddings is None and self.use_azure:
            try:
                self._azure_embeddings = AzureOpenAIEmbeddings(
                    azure_deployment=self.model_name,
                    chunk_size=16  # Azure recommendation: batch size for optimal throughput
                )
                logger.info("Initialized Azure OpenAI embeddings")
            except Exception as e:
                logger.warning(f"Azure embeddings initialization failed: {e}, using fallback")
                self.use_azure = False
        return self._azure_embeddings
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Embed a list of documents."""
        if self.use_azure and self.azure_embeddings:
            try:
                return self.azure_embeddings.embed_documents(texts)
            except Exception as e:
                logger.warning(f"Azure embedding failed: {e}, falling back to local model")
                return self._embed_with_local_model(texts)
        else:
            return self._embed_with_local_model(texts)
    
    def embed_query(self, text: str) -> List[float]:
        """Embed a single query text."""
        if self.use_azure and self.azure_embeddings:
            try:
                return self.azure_embeddings.embed_query(text)
            except Exception as e:
                logger.warning(f"Azure embedding failed: {e}, falling back to local model")
                return self._embed_with_local_model([text])[0]
        else:
            return self._embed_with_local_model([text])[0]
    
    def _embed_with_local_model(self, texts: List[str]) -> List[List[float]]:
        """Embed using local SentenceTransformer model."""
        if self._local_model is None:
            raise RuntimeError("No embedding model available")
        
        embeddings = self._local_model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False
        )
        return embeddings.tolist()
    
    def get_embedding_dimension(self) -> int:
        """Get the dimension of embeddings."""
        if self.use_azure and self.azure_embeddings:
            # Azure OpenAI ada-002 is 1536 dimensions
            return 1536
        elif self._local_model:
            return self._local_model.get_sentence_embedding_dimension()
        else:
            raise RuntimeError("No embedding model available")

