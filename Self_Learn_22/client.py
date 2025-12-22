import asyncio
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, SystemMessage,HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import ToolNode

from typing import TypedDict, Annotated,List
from langgraph.graph import add_messages, StateGraph, END
from langchain_openai import ChatOpenAI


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
            "subtraction":{
                "transport":"streamable_http",
                "url": "http://127.0.0.1:3200/mcp/"
            },
        }
    )
    tools=await client.get_tools()
    # print(tools)


    llmOpenAI=ChatOpenAI(model="gpt-4o-mini")
    agent=llmOpenAI.bind_tools(tools=tools)
    # print(f"agent: {agent}")

    # agent=create_react_agent(model="openai:gpt-4o-mini",
    #                          tools=tools)
    
    #################### LANGGRAPH STARTS #############################
    class BasicChatBot(TypedDict):
        messages: Annotated[List, add_messages]
    
    tool_node=ToolNode(tools=tools,messages_key="messages")

    def chatbot(state:BasicChatBot):
        return {
            "messages":[agent.invoke(input=state["messages"])]
        }

    def tools_router(state:BasicChatBot):
        last_message=state["messages"][-1]

        if hasattr(last_message,"tool_calls") and len(last_message.tool_calls)>0:
            return "tool_node"
        else:
            return "end"
    
    graph=StateGraph(state_schema=BasicChatBot)

    graph.add_node(node="chatbot",action=chatbot)
    graph.add_node(node="tool_node",action=tool_node)
    graph.set_entry_point(key="chatbot")
    
    graph.add_conditional_edges(source="chatbot",
                            path=tools_router,
                            path_map={
                                "tool_node":"tool_node",
                                "end":END
                            })
    graph.add_edge(start_key="tool_node",end_key="chatbot")

    app=graph.compile()
        
    #################### LANGGRAPH  ENDS #############################
        

    # question="How will the weather be in Bangalore today?"
    question="What is the value when 43 is added to 45 and then that sum is subtracted from 240?"
    
    result=await app.ainvoke(input={"messages":HumanMessage(content=question)})

    print(f"result: {result['messages'][-1].content}")

    # messages=result['messages']
    # print(f"All Messages: {messages}")
    # for msg in messages[::-1]:
    #     if isinstance(msg,AIMessage):
    #         print(f"Agent Response: {msg.content}")
    #         break
    #     else:
    #         print("No AIMessage Found")

if __name__=="__main__":
    asyncio.run(main=main())

