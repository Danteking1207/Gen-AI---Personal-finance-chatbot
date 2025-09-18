"""Simple smoke test to validate imports and sample outputs.

Run with: python test_runner.py
"""
from chatbot.nlp import process_user_query
from chatbot.finance_logic import get_finance_advice
from chatbot.utils import format_response


def main() -> None:
    samples = [
        ("How can I save money as a student?", "Student"),
        ("What deductions can I claim for taxes?", "Professional"),
        ("Should I invest in index funds or stocks?", "Professional"),
    ]

    for q, user in samples:
        intent = process_user_query(q)
        advice = get_finance_advice(q, user, intent)
        print("Q:", q)
        print("Detected intent:", intent)
        print("Advice:", format_response(advice))
        print("---")


if __name__ == "__main__":
    main()
