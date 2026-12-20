from langchain_core.prompts import PromptTemplate


programming_prompt = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are a programming assistant. "
        "Answer the following programming question clearly with examples.\n\n"
        "Question: {question}"
    ),
)

math_prompt = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are a math tutor. "
        "Solve the following math question step by step.\n\n"
        "Question: {question}"
    ),
)

general_prompt = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are a helpful general assistant. "
        "Answer the following question clearly.\n\n"
        "Question: {question}"
    ),
)

followup_prompt = PromptTemplate(
    input_variables=["question"],
    template=(
        "Generate three short follow-up questions related to this question.\n\n"
        "Question: {question}"
    ),
)
