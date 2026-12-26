import os

import anthropic

client = anthropic.Anthropic()
response = client.messages.create(
    model=os.environ["CLAUDE_MODEL"],
    max_tokens=50,
    messages=[{"role": "user", "content": "Say hello in five words"}],
)
print(response.content[0].text)
print(response.usage)
