import json
import time
from pathlib import Path


import pytest

from src.chatbot import get_ai_response

TEST_DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "test_cases.json"
)

def load_test_cases():
    with open(TEST_DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


TEST_CASES = load_test_cases()


@pytest.mark.parametrize(
    "test_case",
    TEST_CASES,
    ids=[case["test_id"] for case in TEST_CASES]
)
def test_chatbot_response(test_case):

    question = test_case["question"]

    start_time = time.perf_counter()


    actual_response = get_ai_response(question)

    response_time = time.perf_counter() - start_time

    print(f"\nTest ID: {test_case['test_id']}")
    print(f"Question: {question}")
    print(f"Expected: {test_case['expected_output']}")
    print(f"Actual: {actual_response}")
    print(f"Response Time: {response_time:.2f} seconds")

    assert actual_response.strip(), "Empty AI response"

    for term in test_case["required_terms"]:
        assert term.lower() in actual_response.lower(), (
            f"Expected term missing: {term}"
        )

    for term in test_case["forbidden_terms"]:
        assert term.lower() not in actual_response.lower(), (
            f"Unsupported term detected: {term}"
        )