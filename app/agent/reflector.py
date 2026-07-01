from app.llm.factory import get_llm
from app.prompts.reflection import REFLECTION_PROMPT


class Reflector:

    def __init__(self):

        self.llm = get_llm()

    def review(self, context):

        prompt = REFLECTION_PROMPT.format(
            document=context.final_document
        )

        improved = self.llm.generate(prompt)

        context.final_document = improved

        context.execution_trace.append(
            "Reflection completed"
        )

        return context