"""Tests for multi-agent system."""

import pytest
from agents import (
    AgentOrchestrator,
    DocumentAnalyzerAgent,
    ComplianceCheckerAgent,
    RiskAssessorAgent
)
from agents.base_agent import AgentTask, AgentStatus


class TestBaseAgent:
    """Tests for base agent functionality."""
    
    def test_document_analyzer_init(self):
        """Test document analyzer initialization."""
        agent = DocumentAnalyzerAgent(use_azure=False)
        assert agent.agent_id == "document_analyzer"
        assert agent.status == AgentStatus.IDLE
    
    def test_compliance_checker_init(self):
        """Test compliance checker initialization."""
        agent = ComplianceCheckerAgent(use_azure=False)
        assert agent.agent_id == "compliance_checker"
    
    def test_risk_assessor_init(self):
        """Test risk assessor initialization."""
        agent = RiskAssessorAgent(use_azure=False)
        assert agent.agent_id == "risk_assessor"


class TestAgentOrchestrator:
    """Tests for agent orchestrator."""
    
    def test_orchestrator_init(self):
        """Test orchestrator initialization."""
        orchestrator = AgentOrchestrator(use_azure=False)
        assert len(orchestrator.agents) > 0
        assert len(orchestrator.workflows) > 0
    
    def test_get_agent(self):
        """Test getting agent by ID."""
        orchestrator = AgentOrchestrator(use_azure=False)
        agent = orchestrator.get_agent("document_analyzer")
        assert agent is not None
        assert agent.agent_id == "document_analyzer"
    
    def test_workflow_execution_simple(self):
        """Test simple workflow execution (mocked)."""
        orchestrator = AgentOrchestrator(use_azure=False)
        
        # Note: Full execution would require Azure/OpenAI setup
        # This test verifies the structure is correct
        assert "audit_contract_compliance" in orchestrator.workflows

