# LangChain v1 Starter Kit

## About This Project

This is my first hands-on project using LangChain and Gemini.

The goal of this project was to understand how to connect an LLM through LangChain, manage API keys securely, and see what kind of response LangChain returns behind the scenes.

---

## What I Built

A simple application where:

```text
User Prompt
    ↓
Gemini Model
    ↓
Response
```

Example:

```python
response = llm.invoke("What is LangChain?")
print(response.content)
```

---

## Tech Stack

* Python
* LangChain
* Gemini 2.5 Flash
* python-dotenv
* UV

---

## Project Structure

```text
langchain-v1-starter-kit/

├── .env
├── .gitignore
├── README.md

└── src
    ├── llm.py
    └── main.py
```

---

## What I Learned

### 1. Why LangChain?

Instead of calling Gemini APIs directly, LangChain provides a common interface for working with different LLMs.

Today I am using Gemini, but tomorrow I can switch to OpenAI or Claude with minimal code changes.

---

### 2. Environment Variables

I stored my API key inside a `.env` file instead of hardcoding it in the source code.

```env
GOOGLE_API_KEY=xxxxxx
```

This keeps secrets secure and prevents accidental exposure on GitHub.

---

### 3. LLM Responses Are Not Strings

I initially assumed the response would be plain text.

After checking:

```python
print(type(response))
```

I learned that LangChain returns an `AIMessage` object.

This object contains:

* Response content
* Token usage
* Metadata

---

### 4. Token Usage Tracking

I explored:

```python
response.usage_metadata
```

This shows:

* Input tokens
* Output tokens
* Total tokens

This is useful because token usage directly impacts cost in real-world AI applications.

---

### 5. Debugging Environment Variables

While setting up the project, I faced an issue where Gemini could not find the API key.

Error:

```text
API key required for Gemini Developer API
```

After debugging, I found that the `.env` file was not being loaded correctly.

This helped me understand:

* How `load_dotenv()` works
* How Python resolves file paths
* How to verify environment variables using `os.getenv()`

---

## Sample Output

```python
response = llm.invoke("Explain LangChain in simple words")
print(response.content)
```

Output:

```text
LangChain is a framework that helps developers build applications using Large Language Models.
```

---

## Key Takeaways

From this project, I learned:

* How to connect Gemini using LangChain
* How to manage API keys using `.env`
* How LangChain structures responses using `AIMessage`
* How to inspect token usage and metadata
* How to debug configuration issues

---

```
```
