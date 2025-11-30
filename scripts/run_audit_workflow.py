#!/usr/bin/env python3
"""CLI script for running audit workflows."""

import argparse
import logging
import json
import sys

from agents import AgentOrchestrator
from monitoring.logging_config import setup_logging

setup_logging(log_level="INFO")
logger = logging.getLogger(__name__)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Run multi-agent audit workflow"
    )
    parser.add_argument(
        "--task",
        default="audit_contract_compliance",
        help="Workflow task type (default: audit_contract_compliance)"
    )
    parser.add_argument(
        "--input",
        help="Input JSON file with workflow data"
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
    
    # Load input data
    input_data = {}
    if args.input:
        try:
            with open(args.input, "r") as f:
                input_data = json.load(f)
        except Exception as e:
            logger.error(f"Failed to load input file: {e}")
            sys.exit(1)
    else:
        # Default example data
        input_data = {
            "contract_data": {},
            "transaction_data": {},
            "documents": []
        }
    
    # Initialize orchestrator
    logger.info("Initializing agent orchestrator...")
    orchestrator = AgentOrchestrator(use_azure=args.use_azure)
    
    # Execute workflow
    logger.info(f"Executing workflow: {args.task}")
    try:
        result = orchestrator.execute_workflow(
            workflow_type=args.task,
            input_data=input_data
        )
        
        # Print results
        print("\n" + "="*60)
        print(f"WORKFLOW RESULTS: {args.task}")
        print("="*60)
        print(f"\nStatus: {result.status}")
        print(f"Workflow ID: {result.workflow_id}")
        print(f"\nSummary:\n{result.summary}")
        
        # Save to file if requested
        if args.output:
            output_data = {
                "workflow_id": result.workflow_id,
                "status": result.status,
                "summary": result.summary,
                "results": {
                    k: {
                        "status": v.status.value,
                        "output": v.output,
                        "error": v.error
                    }
                    for k, v in result.results.items()
                }
            }
            with open(args.output, "w") as f:
                json.dump(output_data, f, indent=2)
            logger.info(f"Results saved to {args.output}")
        
    except Exception as e:
        logger.error(f"Workflow execution failed: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

