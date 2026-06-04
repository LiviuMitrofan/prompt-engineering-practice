"""
01 — Prompts as code.

Three ideas:
  1. A prompt is a TEMPLATE with named variables, not a hand-edited string.
  2. Separate the SYSTEM role (stable instructions) from the USER role (data).
  3. Wrap user-supplied data in explicit DELIMITERS so the model can tell
     instructions from content.
"""
from langchain_core.prompts import ChatPromptTemplate
from llm import get_chat_model, banner

# The system message is your app's stable "policy". It rarely changes per request.
# The human message carries the per-request data, fenced in <article> tags so the
# model never confuses the user's text with our instructions.
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a precise technical editor. Summarize the article in exactly {n} "
     "bullet points. Use plain language. Do not add information that is not in "
     "the text."),
    ("human",
     "Summarize the article delimited by <article> tags.\n\n"
     "<article>\n{article}\n</article>"),
])

article = (
    "LangChain provides abstractions for prompts, models, and output parsing. "
    "Its value is letting you swap one model for another with minimal code "
    "changes. Critics note the abstractions move quickly and can hide what the "
    "raw API is doing."
)

if __name__ == "__main__":
    model = get_chat_model()
    # The template renders to a list of role-tagged messages — inspect it:
    messages = prompt.format_messages(n=3, article=article)
    banner("Rendered messages sent to the model")
    for m in messages:
        print(f"[{m.type}] {m.content}\n")

    chain = prompt | model            # pipe: template -> model
    result = chain.invoke({"n": 3, "article": article})
    banner("Model output")
    print(result.content)
