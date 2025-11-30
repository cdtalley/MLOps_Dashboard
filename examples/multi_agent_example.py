"""Example: Multi-agent orchestration for audit workflow."""

import logging
from agents import AgentOrchestrator

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Run multi-agent audit example."""
    # Initialize orchestrator
    orchestrator = AgentOrchestrator(use_azure=True)
    
    # Example input data
    input_data = {
        "contract_data": {
            "payment_terms": "Net 30",
            "amount": 50000,
            "delivery_date": "2024-03-15",
            "vendor": "Acme Corp"
        },
        "transaction_data": {
            "invoice_amount": 50000,
            "invoice_date": "2024-02-15",
            "payment_date": "2024-03-20",
            "vendor": "Acme Corp"
        },
        "documents": [
            {
                "type": "contract",
                "content": "Contract with Acme Corp for $50,000, Net 30 payment terms, delivery by March 15, 2024."
            },
            {
                "type": "invoice",
                "content": "Invoice #12345 from Acme Corp for $50,000, dated February 15, 2024, payment received March 20, 2024."
            }
        ]
    }
    
    logger.info("Executing audit workflow...")
    
    # Execute workflow
    result = orchestrator.execute_workflow(
        workflow_type="audit_contract_compliance",
        input_data=input_data
    )
    
    # Print results
    print("\n" + "="*60)
    print("MULTI-AGENT AUDIT WORKFLOW RESULTS")
    print("="*60)
    print(f"\nWorkflow ID: {result.workflow_id}")
    print(f"Status: {result.status}")
    
    print("\n--- Workflow Summary ---")
    print(result.summary)
    
    print("\n--- Step Results ---")
    for step_id, step_result in result.results.items():
        print(f"\n{step_id}:")
        print(f"  Status: {step_result.status}")
        if step_result.status.value == "completed":
            output = step_result.output
            if "summary" in output:
                print(f"  Summary: {output['summary']}")
            if "compliance_score" in output:
                print(f"  Compliance Score: {output['compliance_score']}/100")
            if "risk_score" in output:
                print(f"  Risk Score: {output['risk_score']}/100")
        elif step_result.error:
            print(f"  Error: {step_result.error}")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()

