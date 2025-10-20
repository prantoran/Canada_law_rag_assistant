```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install openai pytest python-dotenv
pytest -v tests/test_openai_key.py
```