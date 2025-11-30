"""Example: Customer interaction transcription and analysis."""

import logging
from pipelines import TranscriptionPipeline, NLPPipeline

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Run transcription and analysis example."""
    # Initialize pipelines
    transcription_pipeline = TranscriptionPipeline(use_azure=True)
    nlp_pipeline = NLPPipeline(use_azure=True)
    
    # Example: Simulated transcript (in production, this would come from audio)
    sample_transcript = """
    Customer: Hi, I'm calling about my recent order. I received it yesterday but there's a problem.
    
    Agent: I'm sorry to hear that. Can you tell me what the issue is?
    
    Customer: The product I received is damaged. The packaging was torn and the item inside has scratches.
    
    Agent: I apologize for the inconvenience. Let me check your order and arrange a replacement right away.
    We'll also provide expedited shipping at no cost to you.
    
    Customer: Thank you, that would be great. I really need this by Friday for an event.
    
    Agent: Absolutely, I've processed the replacement and it will arrive by Thursday. You'll receive a tracking number shortly.
    
    Customer: Perfect, thank you so much for your help!
    """
    
    logger.info("Analyzing customer interaction...")
    
    # Analyze interaction
    analysis = nlp_pipeline.analyze_interaction(sample_transcript)
    
    # Print results
    print("\n" + "="*60)
    print("CUSTOMER INTERACTION ANALYSIS")
    print("="*60)
    print(f"\nSentiment: {analysis.sentiment} (Score: {analysis.sentiment_score:.2f})")
    print(f"Customer Satisfaction: {analysis.customer_satisfaction:.2%}")
    
    print(f"\nKey Topics:")
    for topic in analysis.key_topics:
        print(f"  - {topic}")
    
    print(f"\nAction Items:")
    for action in analysis.action_items:
        print(f"  - {action}")
    
    print(f"\nEntities Found: {len(analysis.entities)}")
    for entity in analysis.entities[:5]:
        print(f"  - {entity['type']}: {entity['value']}")
    
    print(f"\n--- Summary ---")
    print(analysis.summary)
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()

