import os 
import asyncio
from dotenv import load_dotenv,find_dotenv
from agents import Agent,AsyncOpenAI,OpenAIChatCompletionsModel,Runner
from agents.mcp import MCPServerStreamableHttp,MCPServerStreamableHttpParams,create_static_tool_filter,ToolFilterContext,MCPServer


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


async def get_prompt(ctx:MCPServer,prompt_name:str,**kwargs)->str:
    try:
        prompt_result = await ctx.get_prompt(prompt_name,kwargs)
        content= prompt_result.messages[0].content
        print("promt from server: ",content)
        if hasattr(content,"text"):
            instructions = content.text
        else:
            instructions = str(content)
        return instructions
    except Exception as e:
        print(f"Failed to get instrucitons : {e}")
        return f"You are helpfull assistand Error {e}"


async def main():
    params = MCPServerStreamableHttpParams(url=Mcp_url)
    tool_filter = create_static_tool_filter(allowed_tool_names=["greeting"], blocked_tool_names=["greeting_params"])
    
    async with MCPServerStreamableHttp(
        params=params,
        name="mcp_hello",
        # tool_filter=tool_filter
        # tool_filter = custome_filter,
        cache_tools_list=True
        ) as sdk_client:

        try:
            assistent=Agent(
                name="simple_assistant",
                mcp_servers=[sdk_client],
                instructions=await get_prompt(sdk_client,"doctor",name="sami"),
                model =OpenAIChatCompletionsModel(model="gemini-2.0-flash",openai_client=client)
            )



    

            #static tool filter
            # list = sdk_client.tool_filter["allowed_tool_names"][0]
            # print("tools list static",list)



            async def available_prompt(ctx:MCPServer):
                prompt =await ctx.list_prompts()
                for i,prmomptName in enumerate(prompt.prompts,1):
                    print(i,".",prmomptName.name)
                return 
            await available_prompt(sdk_client)

            result = await Runner.run(assistent,"greet me my name is samiullah")
            print(result.final_output)
        except Exception as e:
            print("error occur while trying agent: e")

if __name__=="__main__":
    asyncio.run(main())