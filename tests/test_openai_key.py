import os
import pytest
import openai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

@pytest.fixture(scope="session")
def openai_api_key():
    """Fixture to retrieve the OpenAI API key from environment variables."""
    key = os.getenv("OPENAI_API_KEY")
    print("key:", key)
    if not key:
        pytest.fail("OPENAI_API_KEY environment variable not set.")
    return key

def test_openai_api_key_validity(openai_api_key):
    """
    Tests if the provided OpenAI API key is valid by attempting a simple API call.
    """
    openai.api_key = openai_api_key
    try:
        # Attempt a simple API call that requires authentication
        # For example, listing models
        print("List of models:", openai.models.list())
        print("\nOpenAI API key is valid.")
    except openai.AuthenticationError:
        pytest.fail("OpenAI API key is invalid or expired.")
    except Exception as e:
        pytest.fail(f"An unexpected error occurred: {e}")
