# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Model an agent loop with state and a stopping condition
# Concepts: state, step, observation, approval, maximum iterations
# Teaching task: Change the coverage rule and inspect the state history.
# Important note: An agent must not expand its own authority.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: deterministic agent state and stopping rules."""

from dataclasses import dataclass, field


@dataclass
class ResearchState:
    """State shared across a bounded research workflow."""

    topic: str
    findings: list[str] = field(default_factory=list)
    history: list[str] = field(default_factory=list)
    status: str = "plan"


def step(state: ResearchState) -> None:
    """Advance exactly one allowed step."""

    state.history.append(state.status)
    if state.status == "plan":
        state.status = "retrieve"
    elif state.status == "retrieve":
        state.findings.extend(["definition found", "example found"])
        state.status = "check"
    elif state.status == "check":
        state.status = "await_human_approval"
    else:
        raise RuntimeError(f"workflow cannot auto-advance from {state.status}")


state = ResearchState(topic="conditional probability")
maximum_steps = 5

for _ in range(maximum_steps):
    print("Before step:", state)
    if state.status == "await_human_approval":
        print("STOP: human approval is required before any publication action.")
        break
    step(state)
else:
    raise RuntimeError("maximum step limit reached without a safe stop")

print("History:", state.history)
