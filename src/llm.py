import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load the secret API keys from your .env file
load_dotenv()

def get_llm():
    """
    Initializes and returns the Groq Language Model.
    """
    llm = ChatGroq(
        temperature=0, 
        # --- THE FIX IS HERE: Updated to the newest model ---
        model_name="llama-3.3-70b-versatile", 
        api_key=os.getenv("GROQ_API_KEY")
    )
    return llm