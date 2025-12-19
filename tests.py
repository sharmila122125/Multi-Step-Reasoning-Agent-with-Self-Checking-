from agent import solve
from llm import MockLLM

def test_discount_problem():
    llm = MockLLM()
    result = solve("10% discount on 500", llm)

    assert result["status"] == "success"
    assert "450" in result["answer"]

def test_time_problem():
    llm = MockLLM()
    result = solve("Train leaves at 14:30 and arrives at 18:05", llm)

    assert result["status"] == "success"

if __name__ == "__main__":
    test_discount_problem()
    test_time_problem()
    print("All tests passed ✅")
