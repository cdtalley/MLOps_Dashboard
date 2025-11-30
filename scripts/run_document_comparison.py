#!/usr/bin/env python3
"""CLI script for document comparison."""

import argparse
import logging
import sys
from pathlib import Path

from rag_system import DocumentComparator
from monitoring.logging_config import setup_logging

setup_logging(log_level="INFO")
logger = logging.getLogger(__name__)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Compare documents using RAG-based semantic similarity"
    )
    parser.add_argument(
        "--contract",
        required=True,
        help="Path to contract document"
    )
    parser.add_argument(
        "--invoice",
        required=True,
        help="Path to invoice document"
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.7,
        help="Similarity threshold (default: 0.7)"
    )
    parser.add_argument(
        "--output",
        help="Output file for results (JSON)"
    )
    parser.add_argument(
        "--use-azure",
        action="store_true",
        default=True,
        help="Use Azure OpenAI (default: True)"
    )
    
    args = parser.parse_args()
    
    # Validate files exist
    if not Path(args.contract).exists():
        logger.error(f"Contract file not found: {args.contract}")
        sys.exit(1)
    
    if not Path(args.invoice).exists():
        logger.error(f"Invoice file not found: {args.invoice}")
        sys.exit(1)
    
    # Initialize comparator
    logger.info("Initializing document comparator...")
    comparator = DocumentComparator(
        use_azure=args.use_azure,
        chunk_size=1000,
        chunk_overlap=200
    )
    
    # Run comparison
    logger.info("Comparing documents...")
    try:
        result = comparator.compare_documents(
            contract_path=args.contract,
            invoice_path=args.invoice,
            threshold=args.threshold
        )
        
        # Print results
        print("\n" + "="*60)
        print("DOCUMENT COMPARISON RESULTS")
        print("="*60)
        print(f"\nSimilarity Score: {result.similarity_score:.2%}")
        print(f"Matched Items: {len(result.matched_items)}")
        print(f"Discrepancies: {len(result.discrepancies)}")
        print(f"\nSummary:\n{result.summary}")
        
        # Save to file if requested
        if args.output:
            import json
            output_data = {
                "similarity_score": result.similarity_score,
                "num_matches": len(result.matched_items),
                "num_discrepancies": len(result.discrepancies),
                "summary": result.summary,
                "discrepancies": result.discrepancies[:10],  # Limit for JSON
                "matches": result.matched_items[:10]
            }
            with open(args.output, "w") as f:
                json.dump(output_data, f, indent=2)
            logger.info(f"Results saved to {args.output}")
        
    except Exception as e:
        logger.error(f"Comparison failed: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

