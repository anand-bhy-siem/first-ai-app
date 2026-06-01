# First AI App

Minimal Streamlit chat app powered by OpenAI.

## Prerequisites

- Python 3.10+
- Virtual environment activated

## Setup

1. Create or update `.env` in this folder:

```env
OPENAI_API_KEY=your_api_key_here
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run

```powershell
python -m streamlit run app.py
```

## Notes

- Default model is `gpt-4o-mini`.
- If API key is missing, the app will show an error and stop safely.
