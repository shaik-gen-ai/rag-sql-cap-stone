from langchain_openai import ChatOpenAI

from langchain.agents import AgentExecutor
from langchain.agents import create_react_agent

from langchain import hub

from agents.tools import (
    rag_search_tool,
    order_status_tool,
    document_upsert_tool
)

from backend.config import (
    OPENAI_API_KEY
)

from backend.logger import logger

# ---------------------------------------------------
# GPT-4o LLM Initialization
# ---------------------------------------------------

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0,
    openai_api_key=OPENAI_API_KEY
)

# ---------------------------------------------------
# Tools Available To Agent
# ---------------------------------------------------

tools = [
    rag_search_tool,
    order_status_tool,
    document_upsert_tool
]

# ---------------------------------------------------
# ReAct Prompt
# ---------------------------------------------------

prompt = hub.pull(
    "hwchase17/react"
)

# ---------------------------------------------------
# Create ReAct Agent
# ---------------------------------------------------

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# ---------------------------------------------------
# Agent Executor
# ---------------------------------------------------

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=5
)

# ---------------------------------------------------
# Main Agent Invocation Function
# ---------------------------------------------------

def invoke_agent(user_query: str):

    try:

        logger.info(
            f"Agent Invoked | Query={user_query}"
        )

        response = agent_executor.invoke(
            {
                "input": user_query
            }
        )

        final_response = response["output"]

        logger.info(
            f"Agent Response Generated"
        )

        return final_response

    except Exception as e:

        logger.exception(
            f"Reactive Agent Failed: {str(e)}"
        )

        return (
            f"Agent Execution Failed: {str(e)}"
        )