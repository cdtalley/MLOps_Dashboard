"""Compliance checker agent for verifying contract compliance."""

import logging
from typing import Dict, Any

from .base_agent import BaseAgent, AgentTask, AgentResult, AgentStatus

logger = logging.getLogger(__name__)


class ComplianceCheckerAgent(BaseAgent):
    """Agent specialized in compliance checking."""
    
    def __init__(self, agent_id: str = "compliance_checker", use_azure: bool = True):
        super().__init__(
            agent_id=agent_id,
            name="Compliance Checker",
            description="Checks documents and transactions for compliance with contracts and regulations",
            use_azure=use_azure
        )
    
    def get_system_prompt(self) -> str:
        return """You are a compliance expert. Your role is to:
1. Check if transactions/documents comply with contract terms
2. Identify violations or discrepancies
3. Assess severity of compliance issues
4. Recommend corrective actions

Be thorough and precise. Flag both explicit violations and potential risks."""
    
    def process_task(self, task: AgentTask) -> AgentResult:
        """Process compliance checking task."""
        input_data = task.input_data
        contract_data = input_data.get("contract_data", {})
        transaction_data = input_data.get("transaction_data", {})
        previous_results = input_data.get("previous_results", {})
        
        # Get document analysis if available
        doc_analysis = None
        if previous_results:
            for result in previous_results.values():
                if isinstance(result, dict) and "analysis" in result:
                    doc_analysis = result.get("analysis")
                    break
        
        prompt = f"""Perform compliance checking:

Contract/Agreement Terms:
{self._format_data(contract_data)}

Transaction/Document Data:
{self._format_data(transaction_data)}

{"Previous Analysis: " + str(doc_analysis) if doc_analysis else ""}

Check for:
1. Terms compliance (payment terms, delivery dates, quantities, etc.)
2. Pricing compliance (agreed rates, discounts, fees)
3. Procedural compliance (approval requirements, documentation)
4. Regulatory compliance (if applicable)

Provide:
- List of compliance issues (if any) with severity
- Compliant items
- Recommendations for resolution
- Overall compliance score (0-100)

Format as structured output."""
        
        try:
            compliance_check = self._call_llm(prompt, context=input_data.get("context"))
            
            # Extract compliance score
            compliance_score = self._extract_compliance_score(compliance_check)
            
            output = {
                "compliance_check": compliance_check,
                "compliance_score": compliance_score,
                "contract_terms_checked": bool(contract_data),
                "transactions_checked": bool(transaction_data),
                "summary": self._extract_summary(compliance_check)
            }
            
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.COMPLETED,
                output=output
            )
        except Exception as e:
            logger.error(f"Compliance check failed: {e}")
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.ERROR,
                error=str(e)
            )
    
    def _format_data(self, data: Dict[str, Any]) -> str:
        """Format data for prompt."""
        if isinstance(data, dict):
            formatted = []
            for key, value in data.items():
                if isinstance(value, (dict, list)):
                    formatted.append(f"{key}: {str(value)[:500]}")
                else:
                    formatted.append(f"{key}: {value}")
            return "\n".join(formatted)
        else:
            return str(data)[:1000]
    
    def _extract_compliance_score(self, text: str) -> int:
        """Extract compliance score from text."""
        import re
        # Look for score patterns like "score: 85" or "85%" or "85/100"
        patterns = [
            r'compliance score[:\s]+(\d+)',
            r'score[:\s]+(\d+)',
            r'(\d+)\s*%',
            r'(\d+)/100'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text.lower())
            if match:
                score = int(match.group(1))
                return min(max(score, 0), 100)  # Clamp to 0-100
        
        return 50  # Default if not found
    
    def _extract_summary(self, text: str) -> str:
        """Extract summary from compliance check."""
        lines = text.split("\n")
        summary_lines = []
        for line in lines[:6]:
            if line.strip() and not line.strip().startswith("#"):
                summary_lines.append(line.strip())
        
        return " ".join(summary_lines[:3]) if summary_lines else text[:200]

