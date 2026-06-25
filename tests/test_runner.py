import unittest
from agenteval.base import AgentInterface, EvalDataset

class DummyAgent(AgentInterface):
    def evaluate(self, input_text: str) -> dict:
        return {
            "label": "scam",
            "reasoning": "dummy",
            "routing_log": {"llm_called": True, "fallback_called": False, "final_source": "llm"}
        }

class DummyDataset(EvalDataset):
    def load(self) -> list:
        return [
            {
                "id": "1",
                "input": "test input",
                "expected_label": "scam",
                "category": "test",
                "notes": ""
            }
        ]

class TestRunner(unittest.TestCase):
    def test_interfaces(self):
        agent = DummyAgent()
        dataset = DummyDataset()
        
        self.assertEqual(agent.evaluate("test")["label"], "scam")
        self.assertEqual(len(dataset.load()), 1)

if __name__ == '__main__':
    unittest.main()
