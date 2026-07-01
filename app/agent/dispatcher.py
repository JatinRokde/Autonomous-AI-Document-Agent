from app.tools.llm_tool import LLMTool


class TaskDispatcher:

    def __init__(self):
        self.llm_tool = LLMTool()

    def dispatch(self, context, task, previous_results):
        """
        Dispatch a task to the appropriate execution tool.

        Currently all execution tasks use the LLM.
        Additional tools (Web Search, Calculator, Database, etc.)
        can be added here in future phases.
        """

        return self.llm_tool.execute(
            context=context,
            task=task,
            previous_results=previous_results
        )