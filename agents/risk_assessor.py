"""Risk assessor agent for evaluating business risks."""

import logging
from typing import Dict, Any

from .base_agent import BaseAgent, AgentTask, AgentResult, AgentStatus

logger = logging.getLogger(__name__)


class RiskAssessorAgent(BaseAgent):
    """Agent specialized in risk assessment."""
    
    def __init__(self, agent_id: str = "risk_assessor", use_azure: bool = True):
        super().__init__(
            agent_id=agent_id,
            name="Risk Assessor",
            description="Assesses risks associated with transactions, contracts, and compliance issues",
            use_azure=use_azure
        )
    
    def get_system_prompt(self) -> str:
        return """You are a risk assessment expert. Your role is to:
1. Identify financial, operational, legal, and reputational risks
2. Assess risk severity and likelihood
3. Prioritize risks by impact
4. Recommend mitigation strategies

Use a structured risk assessment framework (e.g., risk matrix)."""
    
    def process_task(self, task: AgentTask) -> AgentResult:
        """Process risk assessment task."""
        input_data = task.input_data
        compliance_results = input_data.get("previous_results", {})
        transaction_data = input_data.get("transaction_data", {})
        context = input_data.get("context", {})
        
        # Extract compliance issues from previous results
        compliance_issues = []
        if compliance_results:
            for result in compliance_results.values():
                if isinstance(result, dict):
                    check_text = result.get("compliance_check", "")
                    if "non-compliant" in check_text.lower() or "violation" in check_text.lower():
                        compliance_issues.append(check_text[:500])
        
        prompt = f"""Perform risk assessment:

Compliance Issues Found:
{chr(10).join(compliance_issues) if compliance_issues else "No major compliance issues identified"}

Transaction/Context Data:
{self._format_data(transaction_data)}

Additional Context:
{self._format_data(context)}

Assess:
1. Financial risks (payment delays, fraud, losses)
2. Operational risks (process failures, delays)
3. Legal/regulatory risks (contract breaches, penalties)
4. Reputational risks (customer impact, brand damage)

For each risk, provide:
- Risk description
- Severity (Low/Medium/High/Critical)
- Likelihood (Low/Medium/High)
- Impact assessment
- Mitigation recommendations

Provide overall risk score (0-100, higher = more risky) and top 3 priority risks."""
        
        try:
            risk_assessment = self._call_llm(prompt, context=input_data.get("context"))
            
            # Extract risk score
            risk_score = self._extract_risk_score(risk_assessment)
            
            output = {
                "risk_assessment": risk_assessment,
                "risk_score": risk_score,
                "compliance_issues_count": len(compliance_issues),
                "summary": self._extract_summary(risk_assessment)
            }
            
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.COMPLETED,
                output=output
            )
        except Exception as e:
            logger.error(f"Risk assessment failed: {e}")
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
            return "\n".join(formatted) if formatted else "No data provided"
        else:
            return str(data)[:1000] if data else "No data provided"
    
    def _extract_risk_score(self, text: str) -> int:
        """Extract risk score from text."""
        import re
        # Look for risk score patterns
        patterns = [
            r'risk score[:\s]+(\d+)',
            r'score[:\s]+(\d+)',
            r'(\d+)\s*%',
            r'(\d+)/100'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text.lower())
            if match:
                score = int(match.group(1))
                return min(max(score, 0), 100)  # Clamp to 0-100
        
        # Try to infer from severity keywords
        text_lower = text.lower()
        if "critical" in text_lower or "severe" in text_lower:
            return 85
        elif "high" in text_lower:
            return 70
        elif "medium" in text_lower or "moderate" in text_lower:
            return 50
        elif "low" in text_lower:
            return 30
        
        return 50  # Default
    
    def _extract_summary(self, text: str) -> str:
        """Extract summary from risk assessment."""
        lines = text.split("\n")
        summary_lines = []
        for line in lines[:7]:
            if line.strip() and not line.strip().startswith("#"):
                summary_lines.append(line.strip())
        
        return " ".join(summary_lines[:4]) if summary_lines else text[:250]

