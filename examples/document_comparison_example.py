"""Example: Document comparison using RAG."""

import logging
from pathlib import Path
from rag_system import DocumentComparator

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Run document comparison example."""
    # Initialize comparator
    comparator = DocumentComparator(
        chunk_size=1000,
        chunk_overlap=200,
        use_azure=True  # Set to False to use local embeddings
    )
    
    # Example paths (adjust to your documents)
    contract_path = "data/sample_contract.pdf"
    invoice_path = "data/sample_invoice.pdf"
    
    # Check if files exist
    if not Path(contract_path).exists() or not Path(invoice_path).exists():
        logger.warning("Sample documents not found. Creating placeholder example...")
        print("\nExample usage:")
        print(f"comparator = DocumentComparator()")
        print(f"result = comparator.compare_documents('{contract_path}', '{invoice_path}')")
        print(f"print(f'Similarity: {{result.similarity_score:.2f}}')")
        print(f"print(f'Discrepancies: {{len(result.discrepancies)}}')")
        return
    
    # Compare documents
    logger.info("Comparing documents...")
    result = comparator.compare_documents(
        contract_path=contract_path,
        invoice_path=invoice_path,
        threshold=0.7
    )
    
    # Print results
    print("\n" + "="*60)
    print("DOCUMENT COMPARISON RESULTS")
    print("="*60)
    print(f"\nSimilarity Score: {result.similarity_score:.2%}")
    print(f"Matched Items: {len(result.matched_items)}")
    print(f"Discrepancies: {len(result.discrepancies)}")
    
    print("\n--- Summary ---")
    print(result.summary)
    
    if result.discrepancies:
        print("\n--- Discrepancies Found ---")
        for i, disc in enumerate(result.discrepancies[:5], 1):
            print(f"\n{i}. Type: {disc.get('type', 'unknown')}")
            print(f"   Text: {disc.get('contract_text', disc.get('invoice_text', ''))[:100]}...")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()

