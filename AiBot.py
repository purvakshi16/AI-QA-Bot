import os
from openai import OpenAI

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="key",
)
def chat_with_gpt(prompt):
    
    response = client.chat.completions.create(
        model = "anthropic/claude-sonnet-4.5",
        messages=[{"role": "user", "content":prompt}]
    )

    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user_input = input("you: ")
        if user_input.lower() in ["quit","exit","bye"]:
            break

        response = chat_with_gpt(user_input)
        print("bot: ",response)