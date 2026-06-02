from llm import llm

# send a question to the LLM and get back a response object
# (not just text, but a full response with metadata)
response = llm.invoke(
    "What is LangChain?"
)

# print the actual answer/text from the response
print(response.content)
print()

# print what type of object we got back
# (helps understand what LangChain returns)
print(type(response))
print()

# print the metadata like token counts used in the request
# (useful for tracking API usage and costs)
print(response.usage_metadata)
