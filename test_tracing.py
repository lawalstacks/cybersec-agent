"""
LangSmith Tracing Test
Demonstrates observability for AI agent interactions
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI


def test_langsmith_tracing():
    # Load environment variables
    load_dotenv()
    
    # Verify LangSmith is configured
    if not os.getenv("LANGCHAIN_API_KEY"):
        print("⚠️  Warning: LANGCHAIN_API_KEY not set. Tracing will be disabled.")
    else:
        print("✅ LangSmith tracing enabled!")
        print(f"📊 Project: {os.getenv('LANGCHAIN_PROJECT')}")
    
    # Initialize LLM
    USE_LOCAL_LLM = os.getenv("USE_LOCAL_LLM", "false").lower() == "true"
    api_key = os.getenv("OPENAI_API_KEY")
    
    if USE_LOCAL_LLM:
        print("⚠️  Using local LLM for testing. Ensure your local model is running and accessible.")
        llm = ChatOpenAI(
            model="qwen2.5:3b",  # Cost-effective model for development
            temperature=0.7,
            base_url="http://localhost:11434/v1",  # Local LLM endpoint
            api_key=None  # No API key needed for local LLM
        )
    else:
    # Verify API key is loaded 
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables!")
        
        print("🔐 API Key loaded successfully!")
        print(f"🔑 Key prefix: {api_key[:7]}...")
        
        # Initialize the LLM
        print("\n🤖 Initializing AI Agent...")
        llm = ChatOpenAI(
            model="gpt-4o-mini",  # Cost-effective model for development
            temperature=0.7,
            api_key=api_key
        )
        
    
    # Test query - simulating a cybersecurity use case
    messages = [
        SystemMessage(content="You are a cybersecurity AI agent."),
        HumanMessage(content="What are the top 3 OWASP Top 10 vulnerabilities I should prioritize for a web application?")
    ]
    
    print("\n🔍 Running traced query...")
    response = llm.invoke(messages)
    
    print("\n📝 Response received:")
    print(response.content[:200] + "...")
    
    print("\n🎯 Check your LangSmith dashboard to see the trace!")
    print("   URL: https://smith.langchain.com/")

if __name__ == "__main__":
    test_langsmith_tracing()