# Unicorn Startup Chatbot 🦄

A Python-based AI chatbot that answers questions about Indian unicorn startups using a static CSV dataset.
Powered by Mistral AI and LangChain.

## Features
- **Factual Queries**: Ask about specific companies, their sectors, location, and investors.
- **Filtering**: List companies by sector or location.
- **Context Awareness**: Remembers conversation history for follow-up questions.
- **Clarification**: Asks for details if the query is ambiguous.
- **Logging**: detailed logs in `chat.log`.

## Setup

1. **Prerequisites**
   - Python 3.8+
   - A Mistral API Key

2. **Installation**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Setup**
   Create a `.env` file in the root directory:
   ```env
   MISTRAL_API_KEY=your_mistral_api_key_here
   ```

## Usage

Run the chatbot:
```bash
python -m src.main
```

## Architecture

- **`src.data_loader`**: Loads and cleans the `tracxn.csv` data.
- **`src.chatbot`**: Core logic using LangChain's `AgentExecutor`.
   - Uses `ChatMistralAI` model.
   - Defines tools for structured data lookup (`lookup_company`, `filter_companies`).
- **`src.main`**: CLI entry point.

## Assumptions & Limitations
- **Static Data**: The bot only knows about companies in the provided CSV.
- **Token Limit**: While Mistral has a large context, we rely on efficient tool use rather than dumping all data into the prompt every time (though with <200 rows it fits, tool use is more robust).
- **Latency**: DEPENDENT on Mistral API response time.
