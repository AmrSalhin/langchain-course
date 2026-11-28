from dotenv import load_dotenv
from typing import List
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from tavily import TavilyClient
from langchain_tavily import TavilySearch

load_dotenv()

tavily_client = TavilyClient()

class Source(BaseModel):
    """Schema for a source used by the agent."""
    url: str = Field(description="The URL of the source")
    
class AgentResponse(BaseModel):
    """Schema for the agent's response."""
    answer: str = Field(description="The Agent's answer to the user's query")
    sources: List[Source] = Field(default_factory=list, description="A list of sources used to generate the answer")


llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="search for 3 job Postings for Embedded Software Engineer on linkedin and list their details")})
    print(result)


if __name__ == "__main__":
    main()
