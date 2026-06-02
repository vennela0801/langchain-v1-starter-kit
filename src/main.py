from llm import llm

response = llm.invoke(
    "What is LangChain?"
)

print(response.content)
print()
print(type(response))
print()
print(response.usage_metadata)