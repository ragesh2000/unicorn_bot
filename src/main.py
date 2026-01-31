import os
from dotenv import load_dotenv
from src.chatbot import UnicornChatbot
from src.logger import setup_logger

# Load environment variables from .env file if present
load_dotenv()

def main():
    logger = setup_logger()
    logger.info("Starting Unicorn Chatbot...")

    # Check for API Key
    if not os.getenv("MISTRAL_API_KEY"):
        print("WARNING: MISTRAL_API_KEY not found in environment. Please set it in a .env file or export it.")
        return
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "tracxn.csv")
    if not os.path.exists(data_path):
        print(f"Error: Data file not found at {data_path}")
        return

    try:
        bot = UnicornChatbot(data_path)
    except Exception as e:
        print(f"Failed to initialize chatbot: {e}")
        return

    print("Welcome to the Indian Unicorn Startups Chatbot!")
    print("Ask me anything about unicorn startups. Type 'exit' or 'quit' to end.")
    print("-" * 50)

    while True:
        try:
            user_input = input("\nUser: ")
            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                print(bot.metrics.get_summary())
                break
            
            response = bot.process_query(user_input)
            print(f"\nBot: {response}")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}")
            print("An error occurred. Please try again.")

if __name__ == "__main__":
    main()
