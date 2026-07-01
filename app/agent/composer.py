class DocumentComposer:

    def compose(self, context):

        sections = []

        for task in context.tasks:

            if task.result:

                sections.append(
                    f"# {task.title}\n\n{task.result}"
                )

        context.final_document = "\n\n".join(sections)

        return context