from src.agent import run_agent
from src.tools import build_tools
from src.vectorstore import load_vectorstore

vectorstore = load_vectorstore()
tools = build_tools(vectorstore, "8pOrQi74Yd4")

questions = [
    "What does the interviewer say about preparing for an interview?",
    "Give me the link to this video",
    "How many chunks is the transcript split into?",
]

for q in questions:
    answer, used = run_agent(q, tools)
    print("Q:", q)
    print("Tools used:", used)
    print("A:", answer)
    print()