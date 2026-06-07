# API Examples

Example usage of the resume matcher.

```python
from app.agents.matching_agent import MatchingAgent

agent = MatchingAgent()
result = agent.match_resume_to_job(
    "Skills: Python, Django",
    "Looking for a backend engineer with Python and Django experience",
)
print(result)
```

### Google AI Studio example

```python
from app.clients.google_ai_studio_client import GoogleAIStudioClient

llm = GoogleAIStudioClient(
    model="gemini-2.5-flash",
    google_api_key="YOUR_KEY",
)

response = llm.generate_text("Extract the top skills from this resume.")
print(response)
```
