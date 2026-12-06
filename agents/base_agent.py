"""Base agent class for multi-agent system."""

import logging
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum
import uuid

from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

logger = logging.getLogger(__name__)


class AgentStatus(Enum):
    """Agent execution status."""
    IDLE = "idle"
    PROCESSING = "processing"
    COMPLETED = "completed"
    ERROR = "error"


@dataclass
class AgentTask:
    """Task for an agent to process."""
    task_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    task_type: str = ""
    input_data: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)
    priority: int = 0


@dataclass
class AgentResult:
    """Result from agent execution."""
    task_id: str
    agent_id: str
    status: AgentStatus
    output: Dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


class BaseAgent(ABC):
    """Base class for all agents in the multi-agent system."""
    
    def __init__(
        self,
        agent_id: str,
        name: str,
        description: str,
        use_azure: bool = True,
        model: str = "gpt-4"
    ):
        self.agent_id = agent_id
        self.name = name
        self.description = description
        self.use_azure = use_azure
        self.model = model
        self.status = AgentStatus.IDLE
        self._llm = None
        self._conversation_history: List[BaseMessage] = []
    
    @property
    def llm(self):
        """Lazy initialization of LLM."""
        if self._llm is None:
            if self.use_azure:
                self._llm = AzureChatOpenAI(
                    azure_deployment=self.model,
                    temperature=0.1,
                    max_tokens=2000
                )
            else:
                from langchain_openai import ChatOpenAI
                self._llm = ChatOpenAI(model=self.model, temperature=0.1)
        return self._llm
    
    def reset_conversation(self):
        """Reset conversation history."""
        self._conversation_history = []
    
    def add_to_history(self, message: BaseMessage):
        """Add message to conversation history."""
        self._conversation_history.append(message)
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Get system prompt for this agent."""
        pass
    
    @abstractmethod
    def process_task(self, task: AgentTask) -> AgentResult:
        """Process a task and return result."""
        pass
    
    def execute(
        self,
        task: AgentTask,
        context: Optional[Dict[str, Any]] = None
    ) -> AgentResult:
        """Execute a task with context."""
        self.status = AgentStatus.PROCESSING
        logger.info(f"Agent {self.agent_id} processing task {task.task_id}")
        
        try:
            result = self.process_task(task)
            self.status = AgentStatus.COMPLETED
            return result
        except Exception as e:
            logger.error(f"Agent {self.agent_id} error: {e}", exc_info=True)
            self.status = AgentStatus.ERROR
            return AgentResult(
                task_id=task.task_id,
                agent_id=self.agent_id,
                status=AgentStatus.ERROR,
                error=str(e)
            )
        finally:
            if self.status != AgentStatus.ERROR:
                self.status = AgentStatus.IDLE
    
    def _call_llm(
        self,
        prompt: str,
        context: Optional[Dict[str, Any]] = None
    ) -> str:
        """Call LLM with prompt and context."""
        system_prompt = self.get_system_prompt()
        
        if context:
            system_prompt += f"\n\nContext: {context}"
        
        messages = [
            ("system", system_prompt),
            ("human", prompt)
        ]
        
        # Add conversation history if needed
        if self._conversation_history:
            for msg in self._conversation_history[-5:]:  # Last 5 messages
                if isinstance(msg, HumanMessage):
                    messages.append(("human", msg.content))
                elif isinstance(msg, AIMessage):
                    messages.append(("assistant", msg.content))
        
        chat_prompt = ChatPromptTemplate.from_messages(messages)
        chain = chat_prompt | self.llm
        
        response = chain.invoke({})
        result = response.content
        
        # Update conversation history
        self.add_to_history(HumanMessage(content=prompt))
        self.add_to_history(AIMessage(content=result))
        
        return result
    
    def communicate_with(self, other_agent_id: str, message: str) -> str:
        """Communicate with another agent (placeholder for future implementation)."""
        logger.debug(f"Agent {self.agent_id} communicating with {other_agent_id}")
        # In a full implementation, this would route through the orchestrator
        return f"Message received by {other_agent_id}"

