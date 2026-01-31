import os
import logging
from typing import List, Dict, Any, Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain.tools import tool
from langchain_mistralai.chat_models import ChatMistralAI
from langgraph.prebuilt import create_react_agent

from src.data_loader import DataLoader
from src.logger import MetricsTracker

logger = logging.getLogger("chatbot")

class UnicornChatbot:
    def __init__(self, data_file: str):
        self.data_loader = DataLoader(data_file)
        self.chat_history = []
        self.metrics = MetricsTracker()
        self.llm = self._setup_llm()
        self.agent_executor = self._setup_agent()

    def _setup_llm(self):
        """Initialize Mistral LLM."""
        api_key = os.getenv("MISTRAL_API_KEY")
        if not api_key:
            logger.warning("MISTRAL_API_KEY not found.")
        
        return ChatMistralAI(
            model="mistral-large-latest",
            api_key=api_key,
            temperature=0.2
        )

    def _setup_agent(self):
        """Sets up the LangGraph agent with tools."""
        
        @tool
        def lookup_company(name: str) -> str:
            """
            Look up detailed information about a specific company.
            Useful for questions like 'What does X do?' or 'Tell me about X'.
            """
            logger.info(f"Tool call: lookup_company({name})")
            self.metrics.log_tool_usage("lookup_company")
            details = self.data_loader.get_company_details(name)
            if not details:
                return f"No information found for company '{name}'."
            return str(details)

        @tool
        def filter_companies(sector: Optional[str] = None, location: Optional[str] = None) -> str:
            """
            List companies matching a sector or location.
            Useful for 'List fintech companies' or 'Startups in Bengaluru'.
            Args:
                sector: The primary sector to filter by (e.g., 'Fintech', 'Edtech').
                location: The city or location (e.g., 'Bengaluru', 'Mumbai').
            """
            logger.info(f"Tool call: filter_companies(sector={sector}, location={location})")
            self.metrics.log_tool_usage("filter_companies")
            companies = self.data_loader.filter_companies(sector, location)
            if not companies:
                return "No companies found matching criteria."
            return f"Found {len(companies)} companies: {', '.join(companies)}"

        @tool
        def get_all_companies() -> str:
            """Returns a list of all known unicorn companies."""
            logger.info("Tool call: get_all_companies()")
            self.metrics.log_tool_usage("get_all_companies")
            companies = self.data_loader.get_all_companies()
            return f"Available companies: {', '.join(companies)}"

        tools = [lookup_company, filter_companies, get_all_companies]

        system_message = (
            "You are a helpful AI assistant answering questions about Indian unicorn startups. "
            "You have access to a dataset of companies. Use the available tools to find information. "
            "If the user asks a clarification question, ask for details. "
            "If the user asks something you can't answer with the tools, explain why. "
            "Do not output raw JSON unless asked, answer in natural language."
        )

        return create_react_agent(self.llm, tools, prompt=system_message)


    def sanitize_input(self, user_input: str) -> str:
        """Basic sanitization of user input."""
        # Trim whitespace
        sanitized = user_input.strip()
        return sanitized

    def chat_loop(self):
        """Interactive loop, but here we just process single query logic."""
        pass

    def process_query(self, user_input: str) -> str:
        """Process a single user query."""
        sanitized_input = self.sanitize_input(user_input)
        
        if not sanitized_input:
            return "Please provide a valid query."

        self.metrics.log_query()
        logger.info(f"User Query: {sanitized_input}")

        try:
            messages = self.chat_history + [HumanMessage(content=sanitized_input)]
            
            response = self.agent_executor.invoke({"messages": messages})
            
            # Extract last message
            output_message = response["messages"][-1]
            output = output_message.content
            
            # Update history
            self.chat_history.append(HumanMessage(content=sanitized_input))
            self.chat_history.append(AIMessage(content=output))
            
            logger.info(f"Bot Response: {output}")
            return output

        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return "I encountered an error processing your request. Please check valid API keys or try again."
