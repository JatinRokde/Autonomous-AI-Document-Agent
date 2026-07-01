from app.llm.factory import get_llm
from app.prompts.executor import EXECUTOR_PROMPT

class LLMTool:

    def __init__(self):
        self.llm = get_llm()

    def execute(self, context, task, previous_results):

        prompt = EXECUTOR_PROMPT.format(
            request=context.request,
            goal=context.goal,
            task=task.title,
            previous_results=previous_results
        )

        return self.llm.generate(prompt)