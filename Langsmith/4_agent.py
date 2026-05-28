from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent


import requests

load_dotenv()

# Search Tool
search_tool = DuckDuckGoSearchRun()

# Custom Tool
@tool
def get_weather_data(city: str) -> str:
    """
    Fetch current weather for a city.
    """

    url = f"https://api.weatherstack.com/current?access_key=YOUR_API_KEY&query={city}"

    response = requests.get(url)

    return str(response.json())

# LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Modern Agent
agent = create_agent(
    model=llm,
    tools=[search_tool, get_weather_data],
    system_prompt="""
    You are a helpful AI assistant.
    Use tools whenever necessary.
    """
)

# Invoke
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "What is the current temp of Gurgaon?"
        }
    ]
})

print(response)