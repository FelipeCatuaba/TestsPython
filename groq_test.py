from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

client = Groq()
completion = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
      {
        "role": "user",
        "content": "Sou um desenvolvedor Java Senior, mas preciso de um direcionamento do que estudar para elevar minha carreira para o próximo nível. Quais tecnologias, frameworks ou áreas de conhecimento eu deveria focar para me tornar um desenvolvedor Full Stack altamente qualificado e requisitado no mercado?"
      }
    ],
    temperature=1,
    max_completion_tokens=8192,
    top_p=1,
    reasoning_effort="medium",
    stream=True,
    stop=None
)

for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")
