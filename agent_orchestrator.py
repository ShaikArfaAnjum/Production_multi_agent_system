from tools.tool_selector import select_tool

class AgentOrchestrator:
    def run(self, task: str):
        tool = select_tool(task)
        return tool.run(task)
