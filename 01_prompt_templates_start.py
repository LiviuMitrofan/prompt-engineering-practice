"""
01 — Prompts as code.

TODO:
  1. Build a ChatPromptTemplate with a system and a human message.
  2. Use a named variable (e.g. {n}) in the system role and {article} in the human role.
  3. Print the rendered messages, then invoke the chain and print the output.
"""
from langchain_core.prompts import ChatPromptTemplate
from llm import get_chat_model, banner


article = (
    "LangChain provides abstractions for prompts, models, and output parsing. "
    "Its value is letting you swap one model for another with minimal code changes."
)


def main():
    model = get_chat_model()

    # TODO: define prompt
    # TODO: render and print messages
    # TODO: invoke chain and print result


if __name__ == "__main__":
    main()
