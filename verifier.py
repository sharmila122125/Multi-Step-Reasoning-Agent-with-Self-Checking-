from prompts import VERIFIER_PROMPT

class Verifier:
    def __init__(self, llm):
        self.llm = llm

    def verify(self, question: str, solution: dict) -> dict:
        input_text = f"""
        Question: {question}
        Proposed solution: {solution['answer']}
        """

        verdict = self.llm.call(VERIFIER_PROMPT, input_text)

        return {
            "check_name": "solution_consistency_check",
            "passed": verdict == "PASS",
            "details": verdict
        }
