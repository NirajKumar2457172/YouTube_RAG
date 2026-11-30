from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from src.llm import get_llm


def run_agent(question, tools):
    llm = get_llm().bind_tools(tools)
    tool_map = {t.name: t for t in tools}

    messages = [
        SystemMessage(content="You answer questions about one YouTube video. "
                              "Use the tools to find information. Do not make things up."),
        HumanMessage(content=question),
    ]
    used_tools = []

    for _ in range(4):                       # at most 4 rounds
        reply = llm.invoke(messages)
        messages.append(reply)

        if not reply.tool_calls:             # no tool needed -> final answer
            return reply.content, used_tools

        for call in reply.tool_calls:        # run each tool the LLM asked for
            used_tools.append(call["name"])
            result = tool_map[call["name"]].invoke(call["args"])
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))

    return reply.content, used_tools