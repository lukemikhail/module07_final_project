
from chatbot import SupportChatbot


class FakeTools:
    """A simple toolbox for testing the chatbot."""

    def __init__(self):
        self.calls = []

    def tool_list(self):
        return []

    def run(self, name, arguments, history):
        self.calls.append((name, arguments))
        return "Order C100 has shipped."


class FakeModel:
    """A model that returns prepared responses in order."""

    def __init__(self, decisions):
        if isinstance(decisions, list):
            self.decisions = decisions
        else:
            self.decisions = [decisions]

        self.calls = 0

    def decide(self, instructions, history, tools):
        self.calls += 1

        if len(self.decisions) > 1:
            return self.decisions.pop(0)

        return self.decisions[0]


def make_bot(decision):
    tools = FakeTools()
    model = FakeModel(decision)
    bot = SupportChatbot("Sunny", "Test instructions", tools, model)
    return bot, tools, model


def test_payment_question_goes_to_human():
    bot, _tools, model = make_bot({"text": "AI response"})

    reply = bot.respond("Can I make a payment?")

    assert "human agent" in reply
    assert model.calls == 0


def test_card_question_goes_to_human():
    bot, _tools, model = make_bot({"text": "AI response"})

    reply = bot.respond("Can I use another card?")

    assert "human agent" in reply
    assert model.calls == 0


def test_normal_message_uses_model():
    bot, _tools, model = make_bot({"text": "Hello! How can I help?"})

    reply = bot.respond("Hello")

    assert reply == "Hello! How can I help?"
    assert model.calls == 1


def test_tool_request_runs_through_toolbox():
    tool_decision = {
        "tool": "look_up_order",
        "arguments": {"order_id": "C100"}
    }

    final_decision = {"text": "Order C100 has shipped."}

    bot, tools, _model = make_bot([tool_decision, final_decision])

    reply = bot.respond("Has order C100 shipped?")

    assert tools.calls == [
        ("look_up_order", {"order_id": "C100"})
    ]
    assert reply == "Order C100 has shipped."


def test_conversation_history_is_recorded():
    bot, _tools, _model = make_bot({"text": "Welcome!"})

    bot.respond("Hello")

    assert bot.count_user_messages() == 1
    assert len(bot.history) == 2


def test_model_failure_returns_error_message():
    bot, _tools, _model = make_bot(None)

    reply = bot.respond("Hello")

    assert "can't answer" in reply


def test_tool_calls_stop_after_three_rounds():
    decision = {
        "tool": "look_up_order",
        "arguments": {"order_id": "C100"}
    }

    bot, tools, _model = make_bot(decision)

    reply = bot.respond("Has order C100 shipped?")

    assert len(tools.calls) == 3
    assert "couldn't finish" in reply
