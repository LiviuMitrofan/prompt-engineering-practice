"""
02 — Few-shot prompting.

TODO:
  1. Define a list of examples (dicts with "input" / "output" keys).
  2. Build an example_prompt and a FewShotChatMessagePromptTemplate from them.
  3. Combine with a system message and a final human turn into a ChatPromptTemplate.
  4. Invoke the chain on a couple of test inputs and print the predicted labels.
"""
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate
from llm import get_chat_model, banner


def main():
    model = get_chat_model()

    # TODO: define examples
    # TODO: build example_prompt and few_shot template
    # TODO: build full prompt
    # TODO: invoke chain and print results


if __name__ == "__main__":
    main()
