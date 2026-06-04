"""
02 — Few-shot prompting.

When you want a specific format or behavior, *showing* the model 2-4 examples
is usually more reliable than *describing* it. Keep examples in data, not prose,
so you can add/remove them without touching the instructions.
"""
from langchain_core.prompts import (
    ChatPromptTemplate, FewShotChatMessagePromptTemplate)
from llm import get_chat_model, banner

# Task: classify a support message as one of {billing, bug, feature, other}.
# Examples live as data — a list you can grow, version, and test.
examples = [
    {"input": "You charged my card twice this month.", "output": "billing"},
    {"input": "The export button does nothing on Safari.", "output": "bug"},
    {"input": "Could you add dark mode?", "output": "feature"},
    {"input": "Just wanted to say thanks, great product!", "output": "other"},
]

example_prompt = ChatPromptTemplate.from_messages([
    ("human", "{input}"),
    ("ai", "{output}"),
])

few_shot = FewShotChatMessagePromptTemplate(
    example_prompt=example_prompt,
    examples=examples,
)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Classify the support message into exactly one label: "
     "billing, bug, feature, or other. Reply with only the label."),
    few_shot,                          # <- the examples get injected here
    ("human", "{input}"),
])

if __name__ == "__main__":
    model = get_chat_model()
    chain = prompt | model
    for text in ["My invoice shows the wrong VAT rate.",
                 "App crashes when I upload a 50MB file."]:
        out = chain.invoke({"input": text})
        banner(f"Input: {text}")
        print("Predicted label:", out.content.strip())
