from prompts import PLANNER_PROMPT

class Planner:
    def __init__(self, llm):
        self.llm = llm

    def plan(self, question: str) -> str:
        return self.llm.call(PLANNER_PROMPT, question)
