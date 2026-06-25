from agenteval.base import AgentInterface, EvalDataset

class ExampleAgent(AgentInterface):
    """
    A template for how to wrap your own agent pipeline
    for use with agenteval.
    """
    def evaluate(self, input_text: str) -> dict:
        # 1. Call your actual agent/pipeline here
        # result = my_agent.invoke(input_text)
        
        # 2. Extract the required fields from your agent's response
        # and return them in this standard format.
        return {
            "label": "scam", # The final classification or decision
            "reasoning": "The message asks for an OTP which is suspicious.", # The LLM's explanation
            "routing_log": { # Telemetry showing which tools/layers were used
                "llm_called": True,
                "fallback_called": False,
                "final_source": "llm"
            }
        }

class ExampleDataset(EvalDataset):
    """
    A template for how to load your evaluation dataset.
    """
    def load(self) -> list:
        # Load from JSON, CSV, database, etc.
        return [
            {
                "id": "example_001",
                "input": "Please share your OTP.",
                "expected_label": "scam",
                "category": "otp",
                "notes": "Classic OTP phishing attempt."
            }
        ]
