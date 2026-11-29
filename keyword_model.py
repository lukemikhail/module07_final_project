
import re


class KeywordModel:
    """A backup model that uses simple keyword rules."""

    def decide(self, instructions, history, tools):
        last = history[-1]

        if last["role"] == "tool":
            return {"text": last["content"]}

        user_messages = [
            message["content"]
            for message in history
            if message["role"] == "user"
        ]

        text = last["content"].lower()

        # Find the most recent address-change request.
        address_start = None

        for index, message in enumerate(user_messages):
            lowered = message.lower()
            if "address" in lowered and any(
                word in lowered for word in ["change", "update", "new"]
            ):
                address_start = index

        if address_start is not None:
            address_messages = user_messages[address_start:]
            address_conversation = " ".join(address_messages)

            order_match = re.search(
                r"\bC\d{3}\b", address_conversation, re.IGNORECASE
            )

            address_match = re.search(
                r"\b\d+\s+[\w .'-]+"
                r"(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln|Drive|Dr|"
                r"Boulevard|Blvd|Court|Ct|Way|Circle|Cir)\b",
                address_conversation,
                re.IGNORECASE
            )

            if not order_match:
                return {"text": "What is your order ID?"}

            if not address_match:
                return {"text": "What is your new shipping address?"}

            return {
                "tool": "request_address_change",
                "arguments": {
                    "order_id": order_match.group(0).upper(),
                    "new_address": address_match.group(0).strip()
                }
            }

        conversation = " ".join(user_messages)
        order_match = re.search(r"\bC\d{3}\b", conversation, re.IGNORECASE)

        if "order" in text or "shipped" in text or "delivery" in text:
            if order_match:
                return {
                    "tool": "look_up_order",
                    "arguments": {"order_id": order_match.group(0).upper()}
                }

            return {"text": "What is your order ID?"}

        products = [
            "camping tent",
            "hiking backpack",
            "sleeping bag",
            "camping stove",
            "hiking boots"
        ]

        if any(word in text for word in ["stock", "price", "available"]):
            for product in products:
                if product in conversation.lower():
                    return {
                        "tool": "check_stock",
                        "arguments": {"name": product}
                    }

            return {"text": "Which product would you like me to check?"}

        if "hello" in text or "hi" in text:
            return {"text": "Hello! How can I help you today?"}

        return {
            "text": "I'm not sure how to help with that. I can look up orders or check product stock."
        }
