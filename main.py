
from chatbot import SupportChatbot
from database import approve_request, reject_request, waiting_requests
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import INSTRUCTIONS, MODEL_NAME
from toolbox import Toolbox

DB_FILE = "coastal.db"

# Set up the database tools.
tools = Toolbox(DB_FILE)

# Set up the AI model and backup model.
ollama_model = OllamaModel(MODEL_NAME)
backup_model = KeywordModel()
model = FallbackModel(ollama_model, backup_model)

# Create Sunny.
bot = SupportChatbot("Sunny", INSTRUCTIONS, tools, model)

print("Welcome to Coastal Outfitters!")
print("I'm Sunny, your customer support assistant.")
print("Type quit to end the conversation.\n")

user_message = input("You: ")

while user_message.lower() != "quit":
    response = bot.respond(user_message)
    print(f"\n{bot.name}: {response}\n")
    user_message = input("You: ")

print("\nConversation ended.")
print(f"Messages in this conversation: {len(bot.history)}")

# Allow staff to review address change requests.
print("\nStaff Review")

requests = waiting_requests(DB_FILE)

if not requests:
    print("There are no address change requests waiting for approval.")

for request in requests:
    number = request["number"]
    order_id = request["order_id"]
    new_address = request["new_value"]

    print(f"\nRequest #{number}")
    print(f"Order: {order_id}")
    print(f"New address: {new_address}")

    answer = input("Approve this request? (yes/no): ").strip().lower()

    if answer == "yes":
        print(approve_request(DB_FILE, number))
    else:
        print(reject_request(DB_FILE, number))

print("\nThank you for using Coastal Outfitters!")
