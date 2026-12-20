from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableParallel

from prompts import programming_prompt, math_prompt, general_prompt, followup_prompt
from schemas import ChatResponse

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

structured_llm = llm.with_structured_output(ChatResponse)


def is_programming(data):
    text = data["question"].lower()
    keywords = ["code", "python", "java", "function", "program", "bug", "error", "algorithm"]
    return any(word in text for word in keywords)


def is_math(data):
    text = data["question"].lower()
    keywords = ["math", "calculate", "equation", "solve", "integral", "derivative", "sum", "number"]
    return any(word in text for word in keywords)


branch = RunnableBranch(
    (is_programming, programming_prompt | structured_llm),
    (is_math, math_prompt | structured_llm),
    general_prompt | structured_llm,
)

chain = RunnableParallel(
    response=branch,
    followups=followup_prompt | llm | StrOutputParser(),
)


def get_response(question):
    return chain.invoke({"question": question})
