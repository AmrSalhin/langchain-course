from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient
from langchain_tavily import TavilySearch

load_dotenv()

tavily_client = TavilyClient()


llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="search for 3 job Postings for Embedded Software Engineer on linkedin and list their details")})
    print(result)


if __name__ == "__main__":
    main()
