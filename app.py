import streamlit as st
from src.agent import build_agent
from src.prompts import SYSTEM_PROMPT # <--- Import the prompt here

st.set_page_config(
    page_title="Autonomous Research Agent", 
    layout="wide",
    initial_sidebar_state="expanded"
)

with st.sidebar:
    st.title("Research Parameters")
    st.markdown(
        """
        This tool uses autonomous agentic workflows to research and synthesize information.
        
        **How it works:**
        1. Takes your query.
        2. Executes live web searches.
        3. Synthesizes findings into a comprehensive report.
        """
    )
    st.divider()
    st.caption("Powered by Groq, Tavily, and LangGraph")

st.title("Autonomous Research System")
st.markdown("Enter a subject below to initiate an automated research sequence.")

agent = build_agent()

topic = st.text_area(
    "Research Subject", 
    placeholder="e.g., Market analysis of the global EV industry in 2024",
    height=100
)

if st.button("Initiate Research", type="primary"):
    if not topic:
        st.error("Please specify a research subject to continue.")
    else:
        st.divider()
        st.info("System initializing... Executing search parameters.")
        
        with st.spinner("Compiling report. This process may take a moment..."):
            
            # --- THE FIX IS HERE ---
            # We pass the system prompt first, then the user's topic
            inputs = {
                "messages": [
                    ("system", SYSTEM_PROMPT),
                    ("user", topic)
                ]
            }
            
            result = agent.invoke(inputs)
            final_report = result["messages"][-1].content
            
            st.success("Research sequence complete.")
            
            st.markdown("### Executive Summary & Findings")
            st.markdown(final_report)
            
            st.download_button(
                label="Download Report",
                data=final_report,
                file_name="research_report.md",
                mime="text/markdown"
            )