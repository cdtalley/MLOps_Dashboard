"""NLP pipeline for analyzing transcribed customer interactions."""

import logging
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

logger = logging.getLogger(__name__)


@dataclass
class InteractionAnalysis:
    """Analysis results for customer interaction."""
    sentiment: str
    sentiment_score: float
    key_topics: List[str]
    action_items: List[str]
    customer_satisfaction: float
    summary: str
    entities: List[Dict[str, Any]]


class NLPPipeline:
    """NLP pipeline for analyzing customer interactions."""
    
    def __init__(self, use_azure: bool = True):
        self.use_azure = use_azure
        self._llm = None
        self._sentiment_model = None
    
    @property
    def llm(self):
        """Lazy initialization of LLM."""
        if self._llm is None:
            if self.use_azure:
                self._llm = AzureChatOpenAI(
                    azure_deployment="gpt-4",
                    temperature=0.0,
                    max_tokens=2000
                )
            else:
                from langchain_openai import ChatOpenAI
                self._llm = ChatOpenAI(model="gpt-4", temperature=0.0)
        return self._llm
    
    def analyze_interaction(
        self,
        transcript: str,
        context: Optional[Dict[str, Any]] = None
    ) -> InteractionAnalysis:
        """Analyze a customer interaction transcript."""
        logger.info("Analyzing customer interaction")
        
        # Sentiment analysis
        sentiment = self._analyze_sentiment(transcript)
        
        # Topic extraction
        topics = self._extract_topics(transcript)
        
        # Action items
        actions = self._extract_action_items(transcript)
        
        # Customer satisfaction
        satisfaction = self._assess_satisfaction(transcript, sentiment)
        
        # Entity extraction
        entities = self._extract_entities(transcript)
        
        # Generate summary
        summary = self._generate_summary(transcript, sentiment, topics, actions)
        
        return InteractionAnalysis(
            sentiment=sentiment.get("label", "neutral"),
            sentiment_score=sentiment.get("score", 0.5),
            key_topics=topics,
            action_items=actions,
            customer_satisfaction=satisfaction,
            summary=summary,
            entities=entities
        )
    
    def _analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """Analyze sentiment of text."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a sentiment analysis expert. Analyze the sentiment of customer interactions."),
            ("human", """Analyze the sentiment of this customer interaction:

{text}

Provide:
1. Sentiment label (positive, negative, neutral)
2. Confidence score (0-1)
3. Brief explanation

Format as JSON with keys: label, score, explanation""")
        ])
        
        try:
            chain = prompt | self.llm
            response = chain.invoke({"text": text[:2000]})
            
            # Parse response (simplified - in production, use proper JSON parsing)
            import json
            import re
            json_match = re.search(r'\{[^}]+\}', response.content)
            if json_match:
                result = json.loads(json_match.group())
                return result
            else:
                # Fallback
                text_lower = text.lower()
                if any(word in text_lower for word in ["great", "excellent", "thank", "happy", "satisfied"]):
                    return {"label": "positive", "score": 0.7, "explanation": "Positive keywords detected"}
                elif any(word in text_lower for word in ["bad", "terrible", "disappointed", "frustrated", "angry"]):
                    return {"label": "negative", "score": 0.7, "explanation": "Negative keywords detected"}
                else:
                    return {"label": "neutral", "score": 0.5, "explanation": "Neutral sentiment"}
        except Exception as e:
            logger.warning(f"Sentiment analysis failed: {e}")
            return {"label": "neutral", "score": 0.5, "explanation": "Analysis unavailable"}
    
    def _extract_topics(self, text: str) -> List[str]:
        """Extract key topics from text."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Extract key topics from customer interaction."),
            ("human", """Extract the main topics discussed in this interaction:

{text}

Provide a list of 3-5 key topics as a comma-separated list.""")
        ])
        
        try:
            chain = prompt | self.llm
            response = chain.invoke({"text": text[:2000]})
            topics = [t.strip() for t in response.content.split(",")]
            return topics[:5]
        except Exception as e:
            logger.warning(f"Topic extraction failed: {e}")
            return []
    
    def _extract_action_items(self, text: str) -> List[str]:
        """Extract action items from interaction."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Extract action items and follow-ups from customer interaction."),
            ("human", """Extract action items, follow-ups, or commitments from this interaction:

{text}

List each action item on a new line.""")
        ])
        
        try:
            chain = prompt | self.llm
            response = chain.invoke({"text": text[:2000]})
            actions = [a.strip() for a in response.content.split("\n") if a.strip()]
            return actions[:10]
        except Exception as e:
            logger.warning(f"Action item extraction failed: {e}")
            return []
    
    def _assess_satisfaction(
        self,
        text: str,
        sentiment: Dict[str, Any]
    ) -> float:
        """Assess customer satisfaction score (0-1)."""
        base_score = sentiment.get("score", 0.5)
        
        # Adjust based on sentiment label
        if sentiment.get("label") == "positive":
            satisfaction = min(1.0, base_score + 0.2)
        elif sentiment.get("label") == "negative":
            satisfaction = max(0.0, base_score - 0.2)
        else:
            satisfaction = base_score
        
        return satisfaction
    
    def _extract_entities(self, text: str) -> List[Dict[str, Any]]:
        """Extract named entities (simplified)."""
        # In production, use spaCy or similar
        entities = []
        
        # Simple pattern matching for common entities
        import re
        
        # Email
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
        for email in emails:
            entities.append({"type": "EMAIL", "value": email})
        
        # Phone (basic pattern)
        phones = re.findall(r'\b\d{3}-\d{3}-\d{4}\b', text)
        for phone in phones:
            entities.append({"type": "PHONE", "value": phone})
        
        # Dates (basic)
        dates = re.findall(r'\b\d{1,2}/\d{1,2}/\d{4}\b', text)
        for date in dates:
            entities.append({"type": "DATE", "value": date})
        
        return entities
    
    def _generate_summary(
        self,
        text: str,
        sentiment: Dict[str, Any],
        topics: List[str],
        actions: List[str]
    ) -> str:
        """Generate summary of interaction."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Generate a concise summary of customer interaction."),
            ("human", """Summarize this customer interaction:

{text}

Sentiment: {sentiment}
Topics: {topics}
Action Items: {actions}

Provide a 2-3 sentence summary.""")
        ])
        
        try:
            chain = prompt | self.llm
            response = chain.invoke({
                "text": text[:2000],
                "sentiment": sentiment.get("label", "neutral"),
                "topics": ", ".join(topics),
                "actions": ", ".join(actions[:3])
            })
            return response.content
        except Exception as e:
            logger.warning(f"Summary generation failed: {e}")
            return f"Customer interaction with {sentiment.get('label', 'neutral')} sentiment. Topics: {', '.join(topics[:3])}"

    def batch_analyze(
        self,
        transcripts: List[str],
        context: Optional[Dict[str, Any]] = None
    ) -> List[InteractionAnalysis]:
        """Analyze multiple transcripts."""
        results = []
        for transcript in transcripts:
            try:
                analysis = self.analyze_interaction(transcript, context)
                results.append(analysis)
            except Exception as e:
                logger.error(f"Analysis failed for transcript: {e}")
                # Create default analysis
                results.append(InteractionAnalysis(
                    sentiment="neutral",
                    sentiment_score=0.5,
                    key_topics=[],
                    action_items=[],
                    customer_satisfaction=0.5,
                    summary="Analysis unavailable",
                    entities=[]
                ))
        
        return results

