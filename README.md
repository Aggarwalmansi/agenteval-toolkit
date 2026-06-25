# agenteval — Production-grade evaluation for LangGraph agents

Most agent builders measure accuracy. `agenteval` measures accuracy, reasoning groundedness, and routing correctness — the three layers that together determine whether an agent is trustworthy enough to deploy.

## Why three layers?

- **Accuracy alone**: hides routing bugs (our system had 3 categories at 0% while overall accuracy was 53%).
- **Groundedness**: catches hallucinated reasoning even when labels are correct.
- **Routing**: confirms the right component made the final decision.

## Quick start

```python
from agenteval import run_eval
from agenteval.base import AgentInterface, EvalDataset

class MyAgent(AgentInterface):
    def evaluate(self, input: str) -> dict:
        # call your pipeline here
        return {"label": "scam", 
                "reasoning": "Suspicious request", 
                "routing_log": {"llm_called": True, "fallback_called": False, "final_source": "llm"}}

results = run_eval(MyAgent(), MyDataset())
```

## Real-world results:

| Metric | Baseline | After agenteval |
|---|---|---|
| Accuracy | 53.7% | 96.3% |
| Categories at 0% | 3 | 0 |
| Groundedness | unmeasured | 100% |

The accuracy improvement came not from model changes but from finding a silent routing bug — the fallback layer was overriding LLM output before the decision layer, suppressing entire categories. `agenteval`'s routing layer found this in one run.

## LangSmith integration:

`agenteval` natively integrates with LangSmith to log your execution traces and attach granular per-trace correctness feedback, making it easy to identify failing edge cases right in the dashboard. Ensure you have the `LANGSMITH_TRACING=true` environment variable enabled. [LangSmith Documentation](https://docs.smith.langchain.com/)

## Tested on:
- PEG AI (scam detection, 82 cases, 19 categories)
- MeetingMind AI (meeting intelligence, action item extraction)

## What agenteval does NOT do:
It does not auto-fix bugs, does not replace human annotation for edge cases, and does not work out of the box without implementing `AgentInterface`.
