import asyncio
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, SystemMessage,HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

from langchain.agents import create_tool_calling_agent,AgentExecutor


load_dotenv()

async def main():
    client=MultiServerMCPClient(
        connections={
            "weather":{
                "transport":"streamable_http",
                "url": "http://127.0.0.1:3000/mcp/"
            },
            "addition":{
                "transport":"streamable_http",
                "url": "http://127.0.0.1:3100/mcp/"
            },
        }
    )
    tools=await client.get_tools()
    print(tools)

    agent=create_react_agent(model="openai:gpt-4o-mini",
                             tools=tools)

    # question="How will the weather be in Bangalore today?"
    question="What is the value when 43 is added to 45?"
    
    result=await agent.ainvoke({'messages':question})

    messages=result['messages']
    print(f"All Messages: {messages}")
    for msg in messages[::-1]:
        if isinstance(msg,AIMessage):
            print(f"Agent Response: {msg.content}")
            break
        else:
            print("No AIMessage Found")

if __name__=="__main__":
    asyncio.run(main=main())

