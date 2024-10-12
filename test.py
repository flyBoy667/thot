from openai import OpenAI

api_key = ("sk-proj"
           "-P2MB_ReDNeWNi0DpUPe7V12iL_81DJxqbO2npvBCz5gD41BhkEKsgE0hwenns2bacr5oksu1PdT3BlbkFJKLYg0NznIG0VRxhvvwZrqu"
           "WdvFN8e25g4ZwLF36lt11WZzen2LDWjA3CQmQV8lDjZA6SDb8HkA")

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
]

client = OpenAI(api_key=api_key)

messages.append(
    {"role": "user", "content": "La capitale de la France"},
)

chat = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
reply = chat.choices[0].message.content

# completion = client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {
#             "role": "user",
#             "content": "Donne moi La capitale du Mali"
#         }
#     ]
# )

print(reply)
