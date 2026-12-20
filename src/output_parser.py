from typing import Literal
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field, ValidationError

class SupportResponse(BaseModel):
    response : str = Field(description="The reply that should be shown to the customer.")
    intent : Literal["Billing", "Refund", "Technical Support", "General Query", "other"] = Field(description="The category of the customer's latest message.")
    confidence : float = Field(ge=0, le=1, description="How sure the category is, as a number from 0 to 1.")
    requires_human_support : bool = Field(description="True when a human support agent should help the customer.")

def create_output_parser() -> PydanticOutputParser:
    return PydanticOutputParser(pydantic_object=SupportResponse)

def parse_support_response(parser: PydanticOutputParser, model_text: str) -> SupportResponse:
    text = model_text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[1:-1]
        else:
            lines = lines[1:]
        text = "\n".join(lines).strip()
    try:
        return parser.parse(text)
    except (OutputParserException, ValidationError, ValueError):
        return SupportResponse(
            response=(
                "I'm sorry, I could not prepare a complete answer. "
                "Please try again, or contact human support if you still need help."
            ),
            intent="other",
            confidence=0.0,
            requires_human_support=True,
        )
