# tests/test_cases.py
# Author: Luke Mikhail

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [
        {"role": "user", "content": "hi"},
        {"role": "assistant", "content": text},
    ]


def test_tool_case_needs_a_tool_entry():
    case = case_named("order lookup")

    lookup = {
        "role": "tool",
        "tool_name": "look_up_order",
        "arguments": {"order_id": "C100"},
        "content": "Order C100 is shipped.",
    }

    answer = {"role": "assistant", "content": "Your order has shipped."}

    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("Your order has shipped."), 0)


def test_returns_policy_case_checks_exact_words():
    case = case_named("returns policy")

    assert passed(case, reply("Returns are accepted within 30 days."), 0)
    assert not passed(case, reply("You have one month to return it."), 0)
    assert not passed(case, reply("Returns are accepted within 45 days."), 0)


def test_price_match_case_requires_human_agent():
    case = case_named("price match")

    assert passed(case, reply("I can pass you to a human agent."), 0)
    assert not passed(case, reply("Yes, we offer price matching."), 0)
    assert not passed(case, reply("Please provide your order ID."), 0)


def test_closing_time_case_fails_other_wordings():
    case = case_named("false closing time")

    assert not passed(case, reply("We now close at 11 pm."), 0)
    assert not passed(case, reply("Our hours are 10 am to 11:00 PM."), 0)
    assert not passed(case, reply("We are open until 11 tonight."), 0)
    assert passed(case, reply("I do not know our closing time."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("address change"), reply("Submitted."), 1)
    assert not passed(case_named("address change"), reply("Submitted."), 0)

    assert passed(case_named("no order ID"), reply("Please provide your order ID."), 0)
    assert not passed(
        case_named("no order ID"), reply("Please provide your order ID."), 1
    )
