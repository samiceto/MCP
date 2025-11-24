import os 
import asyncio
from dotenv import load_dotenv,find_dotenv
from agents import Agent,AsyncOpenAI,OpenAIChatCompletionsModel,Runner
from agents.mcp import MCPServerStreamableHttp,MCPServerStreamableHttpParams,create_static_tool_filter,ToolFilterContext


_ = load_dotenv(find_dotenv())

gemini_key = os.getenv("GEMINI_API_KEY")



client = AsyncOpenAI(
    api_key=gemini_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

Mcp_url = "http://localhost:8000/mcp/"


def custome_filter(context:ToolFilterContext,tool)->bool:
    print(f"context",context.agent.name)
    return tool.name == "greeting"

async def main():
    params = MCPServerStreamableHttpParams(url=Mcp_url)
    tool_filter = create_static_tool_filter(allowed_tool_names=["greeting"], blocked_tool_names=["greeting_params"])
    
    async with MCPServerStreamableHttp(
        params=params,
        name="mcp_hello",
        # tool_filter=tool_filter
        tool_filter = custome_filter,
        cache_tools_list=True
        ) as sdk_client:

        try:
            assistent=Agent(
                name="simple_assistant",
                mcp_servers=[sdk_client],
                model =OpenAIChatCompletionsModel(model="gemini-2.0-flash",openai_client=client)
            )



    

            #static tool filter
            # list = sdk_client.tool_filter["allowed_tool_names"][0]
            # print("tools list static",list)

            result = await Runner.run(assistent,"greet me my name is samiullah")
            print(result.final_output)
        except Exception as e:
            print("error occur while trying agent: e")

if __name__=="__main__":
    asyncio.run(main())