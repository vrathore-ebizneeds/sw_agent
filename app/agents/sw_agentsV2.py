from promptsV2 import * 
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph_supervisor import create_supervisor
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from langgraph.types import Command
from dotenv import load_dotenv
import os

load_dotenv()

groq_model = os.getenv("GROQ_MODEL")

model = ChatGroq(model=groq_model, temperature=0.75, max_tokens=None)


sw_agent = create_react_agent(
    model=model,
    tools=[],
    prompt=developer_prompt,
    name='sw_agent'
)

tester_agent = create_react_agent(
    model=model,
    tools=[],
    prompt=tester_prompt,
    name='tester_agent'
)

test_developer_agent = create_react_agent(
    model=model,
    tools=[],
    prompt=test_developer_prompt,
    name='test_developer_agent'
)

qa_agent = create_react_agent(
    model=model,
    tools=[],
    prompt=qa_prompt,
    name='qa_agent'
)

manager_agent = create_supervisor(
    model=model,
    agents=[sw_agent, tester_agent, test_developer_agent, qa_agent],
    prompt=manager_prompt,
    add_handoff_back_messages=True,
    output_mode='last_message',
).compile()

user_request = ("Give me a function to add two integers")

for step in manager_agent.stream(
    {"messages": [{"role": "user", "content": user_request}]}
):
    for update in step.values():
        for message in update.get("messages", []):
            message.pretty_print()
