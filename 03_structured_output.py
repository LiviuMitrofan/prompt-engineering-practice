"""
03 — Structured output.

In an app you rarely want prose back — you want data your code can use. Define
a schema with Pydantic and ask the model to fill it. LangChain's
`with_structured_output` wires the schema into the request (JSON mode / tool
calling under the hood) and parses the reply into a typed object.
"""
from typing import Literal
from pydantic import BaseModel, Field
from llm import get_chat_model, banner


class Ticket(BaseModel):
    """A parsed support ticket. Field descriptions double as instructions to the model."""
    category: Literal["billing", "bug", "feature", "other"] = Field(
        default="other", description="The single best category for the message.")
    priority: Literal["low", "medium", "high"] = Field(
        default="low", description="Urgency implied by the message.")
    summary: str = Field(
        default="", description="One-sentence summary, max 15 words.")


message = ("URGENT: production checkout has been failing for all EU customers "
           "for the last hour, we're losing sales.")

if __name__ == "__main__":
    model = get_chat_model()
    # The model is now constrained to return something matching the Ticket schema.
    structured = model.with_structured_output(Ticket)
    ticket: Ticket = structured.invoke(message)

    banner("Typed object your code can rely on")
    print(repr(ticket))
    print("\nAccess fields directly:")
    print("  category :", ticket.category)
    print("  priority :", ticket.priority)
    print("  summary  :", ticket.summary)
