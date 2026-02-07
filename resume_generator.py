from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME
from prompt_engine import build_summary_prompt

client = Groq(api_key=GROQ_API_KEY)


def generate_ai_summary(data, role):

    prompt = build_summary_prompt(data, role)

    chat = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5,
    )

    return chat.choices[0].message.content
