
# with open("text.txt","r") as file:
#     data= file.readline()
#     print(data)
#     with open("text2.txt","w") as file:
#         file.write(f"{data} and this too")





# with open("text.txt","r") as file, open("text2.txt","w") as file2:
#     data= file.readline()
#     print(data)
#     file2.write(f"{data} and this too7")



# import asyncio 
# from contextlib import asynccontextmanager


# @asynccontextmanager
# async def make_connection(name):
#     print("connection staring")
#     yield name
#     print("connection stebleshed")

# async def main():
#     async with make_connection("A") as a:
#         print("this is too much")
# asyncio.run(main())










# import asyncio
# async def get_connections(name):
#     class ctx():
#         async def __aenter__(self):
#             print("connecting")
#             return name
#         async def __aexit__(self,**args):
#             print("connection closed")
#     return ctx()
# async def main():
#     async with  get_connections("A") as a:
#         print(f"the {a} is being used")
# asyncio.run(main())







# import asyncio
# async def get_connection(name):
#     class ctx:
#          async def __aenter__(self):
#             print(f"connctiong.. {name}")
#             return name
#          async def __aexit__(self,exc_type, exc,tb):
#             print(f"connected..{name}")
#     return ctx()
# async def main():
# 	async with  get_connection("A") as a:
# 		async with  get_connection("A") as b:
#                  print(f"using connection:{a} and {b}")

# asyncio.run(main())






# import asyncio
# from contextlib import AsyncExitStack 
# async def get_connection(name):
#     class ctx:
#          async def __aenter__(self):
#             print(f"connctiong.. {name}")
#             return name
#          async def __aexit__(self,exc_type, exc,tb):
#             print(f"connected..{name}")
#     return ctx()
# async def main():
#     async with AsyncExitStack() as stack:
#         a =await stack.enter_async_context(await get_connection("A"))
#         b =await stack.enter_async_context(await get_connection("B"))
#         print(f"using connection:{a} and {locals().get('b')}")
# asyncio.run(main())






from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession
import asyncio
from contextlib import AsyncExitStack

class McpClient:
    def __init__(self, url:str):
        self.url = url
        self.stack= AsyncExitStack()
        self._sess = None
    async def __aenter__(self):
        read,write,_=await self.stack.enter_async_context(
            streamablehttp_client(self.url)
        )
        self._sess = await self.stack.enter_async_context(
            ClientSession(read,write)
        )
        await self._sess.initialize()
        return self

    async def __aexit__(self,*args):
        await self.stack.aclose()

    async def list_tools(self):
        return (await self._sess.list_tools()).tools
    async def call_tools(self,tool_name,*arg,**kwargs):
        return await self._sess.call_tool(tool_name,*arg,**kwargs)
    async def resources(self):
        return await self._sess.resources()

    async def root_list(self):
        return (await self._sess.send_roots_list_changed())

    async def list_resources(self):
        assert self._sess,"session not available"
        return await self._sess.list_resources()

    async def read_docs(self,uri):
        assert self._sess,"session not available"
        document = await self._sess.read_resource(uri)
        return document

    async def list_resource_temp(self):
        assert self._sess,"session not avaiable"
        temp = await self._sess.list_resource_templates()
        return temp

    async def list_prompt(self):
        assert self._sess,"sess not avaiable"
        prompt = await self._sess.list_prompts()
        return prompt

    async def call_prompt(self,name,arg):
        assert self._sess,"sesion not available"
        call_prmpt = await self._sess.get_prompt(name,arguments={"name":arg})
        return call_prmpt
    async def intialize_session(self):
        return await self._sess.initialize()

async def main():
    async with McpClient("http://localhost:8000/mcp") as client:
        # tools = await client.list_tools()
        # for tool in tools:
        #     print(tool.name)
        root = await client.root_list()
        print(root)

        # cal_tool=await client.call_tools(tool_name="read_doc",arguments={"doc_id":"1"})
        # print(cal_tool)
        resourses = await client.list_resources()
        print(resourses.resources[0].uri)
       
        temp = await client.list_resource_temp()
        intro = temp.resourceTemplates[0].uriTemplate.replace("{document}","intro")
        # print(intro)
        document = await client.read_docs(intro)
        print("docs",document.contents[0].text)
        prompt = await client.list_prompt()
        print("prompts",prompt)

        get_prompt=await client.call_prompt("greeting","ali")
        print("call_prompt",get_prompt)

        initialization = await client.intialize_session()
        print("initialize-session",initialization)

        
asyncio.run(main())