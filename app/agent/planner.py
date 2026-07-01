from app.agent.execution_context import ExecutionContext
from app.llm.factory import get_llm
from app.models.planner import PlannerOutput
from app.prompts.planner import get_planner_prompt
from app.utils.json_parser import extract_json


class Planner:

    def __init__(self):
        self.llm = get_llm()

    def create_plan(self, context: ExecutionContext):

        conversation_history = ""

        if context.memory and context.memory.messages:

            history = []

            for message in context.memory.messages:

                history.append(
                    f"{message.role.title()} ({message.message_type}):\n"
                    f"{message.content}"
                )

            conversation_history = "\n\n".join(history)

        prompt = get_planner_prompt(
            request=context.request,
            memory=conversation_history
        )

        response = self.llm.generate(prompt)

        data = extract_json(response)

        plan = PlannerOutput(**data)

        context.goal = plan.goal
        context.assumptions = plan.assumptions
        context.tasks = plan.tasks

        return context