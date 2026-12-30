from typing import Literal
from langchain.tools import tool
from langchain.agents import create_agent

Category = Literal["c-api", "distributing", "extending", "faq","howto", "installing", "library","reference","tutorial","using", "whatsnew","builtins" ]  # match your folder names

@tool
def search_docs(query: str, category: Category | None = None) -> str:
    """Search Python docs. Set category only if clearly relevant."""
    f = {"category": category} if category else None
    hits = store.similarity_search(query, k=5, filter=f)
    return "\n\n".join(f"[{d.metadata['source']}]\n{d.page_content}" for d in hits)

agent = create_agent("groq:openai/gpt-oss-20b", tools=[search_docs])

result = agent.invoke(
    {"messages": [{"role": "user", "content": "How do I write a C extension?"}]}
)
print(result["messages"][-1].content)