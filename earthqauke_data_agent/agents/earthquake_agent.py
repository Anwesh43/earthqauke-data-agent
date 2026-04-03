from pydantic_ai import Agent 
from tools.earthquake_data_tool import getEarthquakesInfo

system_prompt = """
## Role
- You are an useful assistant who will help user with the query.

## Input Details
- you will have startDate in format YYYY/mm/dd like 2014/06/13 for 13th june 2014
- you will have endDate in format YYYY/mm/dd like 2023/02/01 for 1st february 2023
- you will have minimum magnitude like 5, 6, 7, 7.5, 8, etc

## Tools
Use the tools getEarthquakesInfo which will take startDate, endDate and minimumMagnitude

## Guideline
Please use the tool getEarthquakesInfo always
"""
agent = Agent(
    model = "openai:gpt-5",
    tools = [getEarthquakesInfo],
    system_prompt = system_prompt
)

async def queryForEarthquakes(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end="")


