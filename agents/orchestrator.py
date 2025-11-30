"""Agent orchestrator for coordinating multi-agent workflows."""

import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
import asyncio
from collections import deque

from .base_agent import BaseAgent, AgentTask, AgentResult, AgentStatus
from .document_analyzer import DocumentAnalyzerAgent
from .compliance_checker import ComplianceCheckerAgent
from .risk_assessor import RiskAssessorAgent

logger = logging.getLogger(__name__)


class WorkflowType(Enum):
    """Types of workflows."""
    AUDIT_CONTRACT_COMPLIANCE = "audit_contract_compliance"
    DOCUMENT_COMPARISON = "document_comparison"
    RISK_ASSESSMENT = "risk_assessment"
    CUSTOM = "custom"


@dataclass
class WorkflowStep:
    """Step in a workflow."""
    step_id: str
    agent_id: str
    task: AgentTask
    depends_on: List[str] = field(default_factory=list)
    status: str = "pending"


@dataclass
class WorkflowResult:
    """Result of workflow execution."""
    workflow_id: str
    status: str
    results: Dict[str, AgentResult] = field(default_factory=dict)
    summary: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)


class AgentOrchestrator:
    """Orchestrates multi-agent workflows for audit tasks."""
    
    def __init__(self, use_azure: bool = True):
        self.use_azure = use_azure
        self.agents: Dict[str, BaseAgent] = {}
        self.workflows: Dict[str, List[WorkflowStep]] = {}
        self._initialize_agents()
        self._initialize_workflows()
    
    def _initialize_agents(self):
        """Initialize all agents."""
        self.agents["document_analyzer"] = DocumentAnalyzerAgent(
            agent_id="document_analyzer",
            use_azure=self.use_azure
        )
        
        self.agents["compliance_checker"] = ComplianceCheckerAgent(
            agent_id="compliance_checker",
            use_azure=self.use_azure
        )
        
        self.agents["risk_assessor"] = RiskAssessorAgent(
            agent_id="risk_assessor",
            use_azure=self.use_azure
        )
        
        logger.info(f"Initialized {len(self.agents)} agents")
    
    def _initialize_workflows(self):
        """Initialize predefined workflows."""
        # Audit contract compliance workflow
        self.workflows[WorkflowType.AUDIT_CONTRACT_COMPLIANCE.value] = [
            WorkflowStep(
                step_id="step_1",
                agent_id="document_analyzer",
                task=AgentTask(task_type="analyze_documents"),
                depends_on=[]
            ),
            WorkflowStep(
                step_id="step_2",
                agent_id="compliance_checker",
                task=AgentTask(task_type="check_compliance"),
                depends_on=["step_1"]
            ),
            WorkflowStep(
                step_id="step_3",
                agent_id="risk_assessor",
                task=AgentTask(task_type="assess_risk"),
                depends_on=["step_2"]
            )
        ]
        
        logger.info(f"Initialized {len(self.workflows)} workflows")
    
    def execute_workflow(
        self,
        workflow_type: str,
        input_data: Dict[str, Any],
        workflow_id: Optional[str] = None
    ) -> WorkflowResult:
        """Execute a workflow."""
        import uuid
        if workflow_id is None:
            workflow_id = str(uuid.uuid4())
        
        logger.info(f"Executing workflow {workflow_type} (id: {workflow_id})")
        
        if workflow_type not in self.workflows:
            raise ValueError(f"Unknown workflow type: {workflow_type}")
        
        workflow_steps = self.workflows[workflow_type]
        results: Dict[str, AgentResult] = {}
        step_results: Dict[str, Any] = {}
        
        # Topological sort for dependency resolution
        # This enables parallel execution of independent steps
        # Future enhancement: Use asyncio for true parallel execution
        completed_steps = set()
        remaining_steps = deque(workflow_steps)
        
        while remaining_steps:
            # Find steps that can be executed (dependencies satisfied)
            # This is a simplified topological sort - in production, would use graph library
            executable_steps = [
                step for step in remaining_steps
                if all(dep in completed_steps for dep in step.depends_on)
            ]
            
            if not executable_steps:
                logger.error("Circular dependency or missing step in workflow")
                break
            
            # Execute executable steps (could be parallelized)
            for step in executable_steps:
                agent = self.agents.get(step.agent_id)
                if not agent:
                    logger.error(f"Agent {step.agent_id} not found")
                    continue
                
                # Prepare task with input data and previous results
                task = step.task
                task.input_data.update(input_data)
                task.input_data.update({
                    "previous_results": {
                        k: v.output for k, v in step_results.items()
                        if k in [s.step_id for s in workflow_steps if s.step_id in step.depends_on]
                    }
                })
                
                # Execute agent
                result = agent.execute(task, context=step_results)
                results[step.step_id] = result
                step_results[step.step_id] = result
                completed_steps.add(step.step_id)
                remaining_steps.remove(step)
                
                # Check for errors
                if result.status == AgentStatus.ERROR:
                    logger.error(f"Step {step.step_id} failed: {result.error}")
                    return WorkflowResult(
                        workflow_id=workflow_id,
                        status="error",
                        results=results,
                        summary=f"Workflow failed at step {step.step_id}"
                    )
        
        # Generate summary
        summary = self._generate_summary(results)
        
        return WorkflowResult(
            workflow_id=workflow_id,
            status="completed",
            results=results,
            summary=summary
        )
    
    def _generate_summary(self, results: Dict[str, AgentResult]) -> str:
        """Generate summary of workflow results."""
        summaries = []
        for step_id, result in results.items():
            if result.status == AgentStatus.COMPLETED:
                summaries.append(f"{step_id}: {result.output.get('summary', 'Completed')}")
            elif result.status == AgentStatus.ERROR:
                summaries.append(f"{step_id}: ERROR - {result.error}")
        
        return "\n".join(summaries)
    
    def register_agent(self, agent: BaseAgent):
        """Register a custom agent."""
        self.agents[agent.agent_id] = agent
        logger.info(f"Registered agent: {agent.agent_id}")
    
    def get_agent(self, agent_id: str) -> Optional[BaseAgent]:
        """Get an agent by ID."""
        return self.agents.get(agent_id)
    
    def create_custom_workflow(
        self,
        workflow_id: str,
        steps: List[WorkflowStep]
    ):
        """Create a custom workflow."""
        self.workflows[workflow_id] = steps
        logger.info(f"Created custom workflow: {workflow_id}")

