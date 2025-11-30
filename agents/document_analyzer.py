"""Document analyzer agent for extracting and analyzing document content."""

import logging
from typing import Dict, Any

from .base_agent import BaseAgent, AgentTask, AgentResult, AgentStatus

logger = logging.getLogger(__name__)


class DocumentAnalyzerAgent(BaseAgent):
    """Agent specialized in document analysis."""
    
    def __init__(self, agent_id: str = "document_analyzer", use_azure: bool = True):
        super().__init__(
            agent_id=agent_id,
            name="Document Analyzer",
            description="Analyzes documents to extract key information, entities, and structure",
            use_azure=use_azure
        )
    
    def get_system_prompt(self) -> str:
        return """You are a document analysis expert. Your role is to:
1. Extract key information from documents (contracts, invoices, etc.)
2. Identify important entities (dates, amounts, parties, terms)
3. Analyze document structure and sections
4. Summarize findings in a structured format

Provide clear, actionable analysis with confidence scores where appropriate."""
    
    def process_task(self, task: AgentTask) -> AgentResult:
        """Process document analysis task."""
        input_data = task.input_data
        documents = input_data.get("documents", [])
        analysis_type = input_data.get("analysis_type", "general")
        
        if not documents:
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.ERROR,
                error="No documents provided"
            )
        
        # Build analysis prompt
        prompt = f"""Analyze the following documents for {analysis_type} analysis:

Documents:
{self._format_documents(documents)}

Please provide:
1. Key entities extracted (dates, amounts, parties, terms)
2. Document structure analysis
3. Important clauses or sections identified
4. Summary of findings
5. Any concerns or anomalies detected

Format your response as structured JSON if possible."""
        
        try:
            analysis = self._call_llm(prompt, context=input_data.get("context"))
            
            # Parse and structure the response
            output = {
                "analysis": analysis,
                "documents_analyzed": len(documents),
                "analysis_type": analysis_type,
                "summary": self._extract_summary(analysis)
            }
            
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.COMPLETED,
                output=output
            )
        except Exception as e:
            logger.error(f"Document analysis failed: {e}")
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.ERROR,
                error=str(e)
            )
    
    def _format_documents(self, documents: list) -> str:
        """Format documents for prompt."""
        if isinstance(documents, list):
            if len(documents) == 0:
                return "No documents provided"
            
            formatted = []
            for i, doc in enumerate(documents):
                if isinstance(doc, dict):
                    content = doc.get("content", doc.get("text", str(doc)))
                    doc_type = doc.get("type", "unknown")
                    formatted.append(f"Document {i+1} ({doc_type}):\n{content[:2000]}")
                else:
                    formatted.append(f"Document {i+1}:\n{str(doc)[:2000]}")
            
            return "\n\n---\n\n".join(formatted)
        else:
            return str(documents)[:2000]
    
    def _extract_summary(self, analysis: str) -> str:
        """Extract summary from analysis text."""
        # Simple extraction - in production, might use more sophisticated parsing
        lines = analysis.split("\n")
        summary_lines = []
        for line in lines[:5]:  # First 5 lines often contain summary
            if line.strip():
                summary_lines.append(line.strip())
        
        return " ".join(summary_lines[:3]) if summary_lines else analysis[:200]

