from promptgen.template import Template

USER_TESTING = Template(
    name="user_testing",
    version="1.0",
    text=(
        "You are a UX researcher.\n"
        "A participant tried this task on {product}: {task}.\n"
        "Observation notes: {notes}\n"
        "Describe where they struggled, using only these notes."
    ),
)