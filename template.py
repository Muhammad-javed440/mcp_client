from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession, types    
import asyncio
from contextlib import AsyncExitStack
from typing import Any
from pydantic import AnyUrl
import json

class MCPClient:
    def __init__(self, url):
        self.url = url
        self.stack = AsyncExitStack()
        self._sess = None

   
    async def __aenter__(self):
       read, write, _ = await self.stack.enter_async_context( 
            streamablehttp_client(self.url)
            )
       self._sess = await self.stack.enter_async_context(
            ClientSession(read, write)
        )
       await self._sess.initialize()
       return self


    async def __aexit__(self, *args):
        await self.stack.aclose()


      
    async def list_resources(self) -> list[types.Resource]: # type: ignore
        results: types.ListResourcesResult = await self._sess.list_resources()  # type: ignore
        return results.resources 
        

    async def read_resource(self, uri: str) -> types.ReadResourceResult: # type: ignore
        assert self._sess,  "Session not available."
    
        result = await self._sess.read_resource(AnyUrl(uri) ) # type: ignore
        print(f"Read resource from : {result}")
        # print(f"Read resource from dictionary: {result.__dict__}")
        resource= result.contents[0]
        print(f"Resource contents: {resource}")
        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json": # type: ignore
                # Attempt to parse JSON if the content is of type application/json
                try:
                    return json.loads(resource.text)  # type: ignore
                except json.JSONDecodeError as e:
                    print(f"Failed to decode JSON from resource text: {e}")
            return resource.text # type: ignore
        return resource.mimeType # type: ignore
    
        

    async def list_resource_templates(self) -> list[types.ResourceTemplate]: # type: ignore
        assert self._sess,  "Session not available."
        result: types.ListResourceTemplatesResult = await self._sess.list_resource_templates() # type: ignore
        # print(f"List resource templates: {result}")
        # print(f"List resource templates dictionary: {result.__dict__}")
        
        return result.resourceTemplates # type: ignore


async def main():
    async with MCPClient("http://localhost:8000/mcp") as client:
        templates = await client.list_resource_templates()
        intro_uri = templates[0].uriTemplate.replace("{doc_name}", "intro")
        data = await client.read_resource(intro_uri) # type: ignore
        print("Data:", data)

          

if __name__ == "__main__":
    asyncio.run(main())
