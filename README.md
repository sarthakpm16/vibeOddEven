# VibeOddEven

Checks if a number is odd or even using AI.

## Usage

Install the package:
```bash
pip install vibeoddeven
```

Set your OpenAI API key as an environment variable.
```bash
export OPENAI_API_KEY=your_key_here
```

```python
from vibeoddeven import vibeoddeven
result = vibeoddeven([2, 3, 4, 5])
print(result) # [Even, Odd, Even, Odd]
```
