from app.agent.execution_context import ExecutionContext
from app.llm.factory import get_llm
from app.prompts.executor import EXECUTOR_PROMPT
from app.agent.dispatcher import TaskDispatcher


class Executor:

    def __init__(self):
        self.dispatcher = TaskDispatcher()

    def execute(self, context: ExecutionContext):

        previous_results = ""

        for task in context.tasks:

            # Mark task as running
            task.status = "Running"

            prompt = EXECUTOR_PROMPT.format(
                request=context.request,
                goal=context.goal,
                task=task.title,
                previous_results=previous_results
            )

            # Execute task
            result = self.dispatcher.dispatch(
                context,
                task,
                previous_results
            )

            # Store result in the task itself
            task.result = result

            # Mark task as completed
            task.status = "Completed"

            # Add execution trace
            context.execution_trace.append(
                f"Completed: {task.title}"
            )

            # Build context for the next task
            previous_results = "\n".join(
                [
                    f"{t.title}: {t.result[:300]}"
                    for t in context.tasks
                    if t.result
                ]
            )
        return context