from prompts import manager_prompt, developer_prompt, tester_prompt
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph_supervisor import create_supervisor
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from langgraph.types import Command
from dotenv import load_dotenv
from typing import Literal
from pprint import pprint
import os

load_dotenv()

groq_model = os.getenv("GROQ_MODEL")

model = ChatGroq(model=groq_model, temperature=0.75, max_tokens=None)


developer_agent = create_react_agent(
    model=model,
    tools=[],
    prompt=developer_prompt,
    name='developer_agent'
)

tester_agent = create_react_agent(
    model=model,
    tools=[],
    prompt=tester_prompt,
    name='tester_agent'
)

manager_agent = create_supervisor(
    model=model,
    agents=[developer_agent,tester_agent],
    prompt=manager_prompt,
    add_handoff_back_messages=True,
    output_mode='full_history',
).compile()

for chunk in manager_agent.stream(
    {
        "messages": [
            {
                "role": "user",
                "content": "Give me a function to add two integers",
            }
        ]
    }
):
    ...
    # pprint(chunk)

final_message = chunk['supervisor']['messages']
pprint("------------ Final message ------------- ", final_message)

