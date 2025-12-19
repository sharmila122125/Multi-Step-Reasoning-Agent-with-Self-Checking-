from planner import Planner
from executor import Executor
from verifier import Verifier

def solve(question: str, llm, max_retries=2):
    planner = Planner(llm)
    executor = Executor(llm)
    verifier = Verifier(llm)

    retries = 0

    while retries <= max_retries:
        plan = planner.plan(question)
        solution = executor.execute(plan, question)
        check = verifier.verify(question, solution)

        if check["passed"]:
            return {
                "answer": solution["answer"],
                "status": "success",
                "reasoning_visible_to_user": "Solved using verified steps.",
                "metadata": {
                    "plan": plan,
                    "checks": [check],
                    "retries": retries
                }
            }

        retries += 1

    return {
        "answer": None,
        "status": "failed",
        "reasoning_visible_to_user": "Verification failed.",
        "metadata": {"retries": retries}
    }


# ▶ Entry point (IMPORTANT)
import json
from llm import MockLLM

if __name__ == "__main__":
    llm = MockLLM()

    question = input("Enter your question: ")
    result = solve(question, llm)

    print("\nFinal JSON Output:")
    print(json.dumps(result, indent=2))


