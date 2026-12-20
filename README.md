# LangChain Chatbot (RunnableBranch + RunnableParallel)

A chatbot built with LangChain and Streamlit for an assignment. You ask a question, it works out what kind of question it is, sends it to the right prompt, and gives back a structured answer along with a few follow-up questions.

## Features

- Sorts a question into programming, math, or general, and uses a different prompt for each
- Runs the answer and the follow-up questions at the same time
- Returns a fixed set of fields instead of plain text: answer, summary, confidence, category, keywords
- Streamlit chat with history, an input box, and a clear chat button

## RunnableBranch

This is the routing part. Each question goes through a couple of keyword checks. If it looks like programming it takes the programming prompt, if it looks like math it takes the math tutor prompt, and everything else falls back to the general prompt. Whichever branch gets picked sends its prompt to the model. The setup is in `chatbot.py`.

## RunnableParallel

One question, two chains running together. The first is the branch above, which produces the structured answer. The second generates follow-up questions. They run in parallel, so a single call gives you both.

## Pydantic Structured Output

The response shape is a Pydantic model in `schemas.py`. I pass it to `with_structured_output`, so the model has to return those exact fields instead of a blob of text. The app then shows that structured result as JSON.

## Project structure

```
langchain-chatbot/
├── app.py
├── chatbot.py
├── prompts.py
├── schemas.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

1. Clone the repo.
2. Make a virtual environment and activate it.
3. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and add your Groq API key:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. Run the app:

   ```
   streamlit run app.py
   ```

The model is set to `openai/gpt-oss-20b` in `chatbot.py`. You can swap it for another Groq model if you want.
