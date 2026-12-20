from langchain_core.messages import AIMessage

from src import output_parser
from src.prompts import create_chat_prompt
from src.output_parser import SupportResponse, parse_support_response, create_output_parser
from src.models import create_chat_model
from src.memory import add_ai_message, add_user_message, get_messages

def message_to_text(ai_message) -> str:
    if isinstance(ai_message, AIMessage):
        content = ai_message.content
    else:
        content = ai_message
    
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []
        for block in content:
            if isinstance(block, str):
                text_parts.append(block)
            elif isinstance(block, dict):
                text_parts.append(str(block.get("text", "")))
        return "".join(text_parts)
    return str(content)

def get_chat_response(session_id: str, user_message: str, model=None) -> SupportResponse:
    if model is None:
        model = create_chat_model()
    prompt = create_chat_prompt()
    parser = create_output_parser()
    history = get_messages(session_id)
    chain = prompt | model
    try: 
        ai_message = chain.invoke({
            "history": history,
            "user_message": user_message,
            "format_instructions": parser.get_format_instructions(),
        })
    except Exception:
        parsed = SupportResponse(
            response=(
                "I could not reach the AI service. "
                "Check your internet connection and the OPENAI_API_KEY in your .env file, "
                "then try again."
            ),
            intent="other",
            confidence=0.0,
            requires_human_support=True,
        )
    else:
        parsed = parse_support_response(parser, message_to_text(ai_message))
    add_user_message(session_id, user_message)
    add_ai_message(session_id, parsed.response)
    return parsed