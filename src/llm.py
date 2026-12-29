"""Optional Groq call. Returns None without a key or on failure."""
import os
from dotenv import load_dotenv

load_dotenv()

def ask(system, user):
    if not os.getenv("GROQ_API_KEY"):
        return None
    try:
        from groq import Groq
        res = Groq().chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
        return res.choices[0].message.content
    except Exception as e:
        print("LLM unavailable:", e)
        return None
