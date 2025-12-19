from prompts import EXECUTOR_PROMPT

class Executor:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, plan: str, question: str) -> dict:
        input_text = f"Plan:\n{plan}\nQuestion:\n{question}"
        result = self.llm.call(EXECUTOR_PROMPT, input_text)

        return {
            "answer": result,
            "details": "Intermediate steps stored internally"
        }
