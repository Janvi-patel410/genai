import requests
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.tools import tool
import os

load_dotenv()

@tool
def get_weather(city: str) -> str:
    """
    Returns current weather of a city
    """
    print(f"Fetching weather of {city}")

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url)
    data = response.json()

    temp = data["current_condition"][0]["temp_C"]
    condition = data["current_condition"][0]["weatherDesc"][0]["value"]

    return f"Temperature in {city} is {temp}°C with {condition}"


client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

client_with_tools = client.bind_tools([get_weather])

response = client_with_tools.invoke("What is the weather in Ahmedabad?")

print(response.tool_calls)

if response.tool_calls:
    tool_call = response.tool_calls[0]
    tool_name = tool_call["name"]
    tool_args = tool_call["args"]

    if tool_name == "get_weather":
        result = get_weather.invoke(tool_args["city"])
        print(result)

else:
    print(response.content)