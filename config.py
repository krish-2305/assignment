# config.py
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.tools import Tool

# Load environment variables
load_dotenv()

# Check API keys
def check_api_keys():
    if not os.getenv("GOOGLE_API_KEY") or not os.getenv("TAVILY_API_KEY"):
        return False, "Please set GOOGLE_API_KEY and TAVILY_API_KEY in the .env file."
    return True, None

# Initialize LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Initialize Tavily search tool
tavily_tool = TavilySearchResults(tavily_api_key=os.getenv("TAVILY_API_KEY"), max_results=3)

# Simplified search tool
search_tool = Tool(
    name="search",
    description="Search the web using Tavily Search API.",
    func=tavily_tool.run
)