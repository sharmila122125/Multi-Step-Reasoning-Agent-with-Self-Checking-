class MockLLM:
    def call(self, prompt: str, input_text: str) -> str:

        if "planner" in prompt.lower():
            return "1. Parse question\n2. Extract values\n3. Compute\n4. Validate"

        if "executor" in prompt.lower():
            text = input_text.lower()
            if "discount" in text:
                return "Discount = 50, Final price = 450"
            if "train" in text:
                return "Duration = 3 hours 35 minutes"

        if "verifier" in prompt.lower():
            if "450" in input_text or "3 hours 35 minutes" in input_text:
                return "PASS"
            return "FAIL"

        return "UNKNOWN"
