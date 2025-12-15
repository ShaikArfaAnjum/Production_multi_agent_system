import logging
from agents.agent_orchestrator import AgentOrchestrator

logging.basicConfig(
    filename="logs/system.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Orchestrator:
    def __init__(self):
        self.agent = AgentOrchestrator()

    def validate_input(self, task: str):
        if not isinstance(task, str):
            return False, "Input must be a string."
        if task.strip() == "":
            return False, "Input cannot be empty."
        return True, None

    def run(self, task: str):
        is_valid, msg = self.validate_input(task)
        if not is_valid:
            return f"Error: {msg}"

        try:
            return self.agent.run(task)
        except Exception as e:
            return f"System error occurred: {e}"
