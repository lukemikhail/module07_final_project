
from tools import check_stock, look_up_order, request_address_change


class Toolbox:
    """Connect the chatbot to the Coastal Outfitters database."""

    def __init__(self, db_file="coastal.db"):
        self.db_file = db_file

    def tool_list(self):
        """Describe the tools available to the AI model."""
        return [
            {
                "type": "function",
                "function": {
                    "name": "look_up_order",
                    "description": "Look up an order using its order ID.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "order_id": {"type": "string"}
                        },
                        "required": ["order_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "check_stock",
                    "description": "Check the price and stock of a product.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"}
                        },
                        "required": ["name"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "request_address_change",
                    "description": "Request an address change for an order. Staff approval is required.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "order_id": {"type": "string"},
                            "new_address": {"type": "string"}
                        },
                        "required": ["order_id", "new_address"]
                    }
                }
            }
        ]

    def customer_said(self, value, history):
        """Check whether the customer provided a value in their messages."""
        if not isinstance(value, str) or not value.strip():
            return False

        value = value.strip().lower()

        return any(
            message.get("role") == "user"
            and value in message.get("content", "").lower()
            for message in history
        )

    def address_request_said(self, value, history):
        """Check for a detail provided after the latest address-change request."""
        if not isinstance(value, str) or not value.strip():
            return False

        value = value.strip().lower()

        user_messages = [
            message.get("content", "").lower()
            for message in history
            if message.get("role") == "user"
        ]

        # Find the most recent message asking to change an address.
        start = None

        for index, message in enumerate(user_messages):
            if (
                "address" in message
                and any(word in message for word in ["change", "update", "new"])
            ):
                start = index

        if start is None:
            return False

        # Only accept details mentioned during this address-change request.
        return any(value in message for message in user_messages[start:])

    def run(self, name, arguments, history):
        """Run a tool using information actually provided by the customer."""
        if not isinstance(arguments, dict):
            return "I couldn't process that request. Please provide the information again."

        if name == "look_up_order":
            order_id = arguments.get("order_id", "")

            if not self.customer_said(order_id, history):
                return "Please provide your order ID before I look up your order."

            return look_up_order(self.db_file, order_id)

        if name == "check_stock":
            product_name = arguments.get("name", "")

            if not self.customer_said(product_name, history):
                return "Please tell me which product you would like me to check."

            return check_stock(self.db_file, product_name)

        if name == "request_address_change":
            order_id = arguments.get("order_id", "")
            new_address = arguments.get("new_address", "")

            if not self.address_request_said(order_id, history):
                return "Please provide your order ID for this address-change request."

            if not self.address_request_said(new_address, history):
                return "Please provide the new shipping address."

            return request_address_change(
                self.db_file,
                order_id,
                new_address
            )

        return "Sorry, I don't recognize that tool."
