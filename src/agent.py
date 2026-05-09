# src/agent.py

from langgraph.prebuilt import create_react_agent
from src.llm import get_llm
from src.tools import get_search_tool

def build_agent():
    """
    Connects the LLM and the Search Tool together into a loop.
    """
    llm = get_llm()
    tools = [get_search_tool()]
    
    # Just pass the model and the tools. Nice and simple!
    agent_executor = create_react_agent(
        model=llm, 
        tools=tools
    )
    
    return agent_executor