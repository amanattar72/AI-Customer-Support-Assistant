# AI Customer Support Assistant

An AI-powered customer support chatbot built using **Python, Streamlit, LangChain, and Ollama**. The application answers customer queries, maintains conversation history, classifies customer intent, and determines whether human support is required.

The project uses locally hosted Large Language Models (LLMs) through Ollama, allowing users to run an AI customer support assistant without depending on paid cloud AI APIs.

## Features

- **AI-Powered Responses:** Generates responses to customer support queries using a locally hosted LLM.
- **Conversation Memory:** Maintains chat history throughout the current session.
- **Intent Classification:** Automatically categorizes customer queries.
- **Confidence Score:** Provides a confidence score between 0 and 1.
- **Human Support Detection:** Identifies queries that may require human assistance.
- **Structured Output:** Uses Pydantic Output Parser to generate structured responses.
- **Interactive UI:** Provides a simple chat interface using Streamlit.
- **Local LLM Integration:** Uses Ollama to run models locally.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and user interface |
| LangChain | LLM integration and prompt management |
| Ollama | Local LLM execution |
| Mistral | Language model |
| Pydantic | Structured response validation |
| python-dotenv | Environment variable management |

## Supported Categories

The chatbot classifies customer queries into five categories:

1. **Billing:** Invoices, charges, and payment-related questions.
2. **Refund:** Refund requests and money-back queries.
3. **Technical Support:** Troubleshooting and technical issues.
4. **General Query:** General information and customer inquiries.
5. **Other:** Queries that do not fit the above categories.

## Project Structure

```text
AI-Customer-Support-Assistant/
│
├── src/
│   ├── __init__.py
│   ├── chat.py
│   ├── config.py
│   ├── memory.py
│   ├── models.py
│   ├── output_parser.py
│   └── prompts.py
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## How It Works

1. The user enters a customer support query through the Streamlit interface.
2. The application retrieves the existing conversation history.
3. LangChain combines the system prompt, conversation history, and latest user message.
4. Ollama processes the request using the configured local language model.
5. The Pydantic Output Parser validates the generated structured response.
6. The application displays the answer, detected intent, confidence score, and human support requirement.
7. The conversation is stored in session-based memory for future interactions.
