"""
03 — Structured output.

TODO:
  1. Define a Pydantic BaseModel with at least two typed fields (e.g. category, priority, summary).
  2. Use model.with_structured_output(YourSchema) to get a structured model.
  3. Invoke it on a support message and print the resulting typed object.
"""
from typing import Literal
from pydantic import BaseModel, Field
from llm import get_chat_model, banner


message = (
    "URGENT: production checkout has been failing for all EU customers "
    "for the last hour, we're losing sales."
)


def main():
    model = get_chat_model()

    # TODO: define Pydantic schema
    # TODO: create structured model with model.with_structured_output(...)
    # TODO: invoke and print the typed result


if __name__ == "__main__":
    main()
