import os
import sys

# Ensure agenteval is in path
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from agenteval import run_eval
from agenteval.base import AgentInterface, EvalDataset

class MockPegAIPipeline(AgentInterface):
    """A mock implementation of the PEG AI pipeline that simulates responses without API calls."""
    def evaluate(self, input_text: str) -> dict:
        # Mock logic
        if "OTP" in input_text.upper():
            return {
                "label": "scam",
                "reasoning": "The message explicitly asks for an OTP, which is a common phishing pattern.",
                "routing_log": {
                    "llm_called": True,
                    "fallback_called": False,
                    "final_source": "llm"
                }
            }
        else:
            return {
                "label": "safe",
                "reasoning": "The message appears to be a normal conversational query.",
                "routing_log": {
                    "llm_called": True,
                    "fallback_called": False,
                    "final_source": "llm"
                }
            }

class MockPegAIDataset(EvalDataset):
    """A minimal mock dataset."""
    def load(self) -> list:
        return [
            {
                "id": "mock_otp_001",
                "input": "Dear user, please share your OTP to unlock your account.",
                "expected_label": "scam",
                "category": "otp",
                "notes": "Classic OTP."
            },
            {
                "id": "mock_safe_001",
                "input": "Hey, what time is the meeting tomorrow?",
                "expected_label": "safe",
                "category": "conversational",
                "notes": "Normal chat."
            },
            {
                "id": "mock_fail_001",
                "input": "Send me your OTP for the pizza delivery.",
                "expected_label": "safe", # An edge case where we expect safe but mock will predict scam
                "category": "delivery",
                "notes": "Delivery exception."
            }
        ]

if __name__ == "__main__":
    print("Running Mock PEG AI Demo...")
    # NOTE: Since this mock returns reasoning but we are not using real LLM-as-judge in this mock run
    # (to avoid requiring API keys), we temporarily patch the groundedness evaluator in the runner 
    # to always return a passing score for demonstration purposes, OR we just let the default 
    # runner run if we have an API key. 
    # For a completely offline demo, we'll patch evaluate_groundedness.
    
    import agenteval.runner
    agenteval.runner.check_groundedness = lambda input_text, label, reasoning: {
        "verdict": "grounded",
        "explanation": "MOCK: The reasoning supports the label."
    }

    # Also disable LangSmith for the demo if no key is present
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["LANGCHAIN_TRACING_V2"] = "false"
    
    run_eval(MockPegAIPipeline(), MockPegAIDataset(), name="Mock PEG AI")
