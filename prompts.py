PLANNER_PROMPT = """
You are a planner.
Given a question, output a numbered step-by-step plan.
"""

EXECUTOR_PROMPT = """
You are an executor.
Follow the given plan and compute the solution.
"""

VERIFIER_PROMPT = """
You are a verifier.
Check if the proposed solution is correct.
Return PASS or FAIL with a short reason.
"""
