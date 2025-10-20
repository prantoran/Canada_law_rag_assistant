import os
import sys
sys.path.append('../')

import openai
from dotenv import load_dotenv

from src.retrieval.hybrid_retriever import HybridRetriever
from src.llm.llm_client import LLMClient
from src.llm.prompt_strategies import PromptStrategy

load_dotenv()

def main():
    key = os.getenv("OPENAI_API_KEY")
    print("ley:", key)
    # openai.api_key = openai_api_key
    retriever = HybridRetriever()
    llm_client = LLMClient()
    query = "How are overtime hours taxed in Canada?"
    docs = retriever.retrieve(query)
    answer = llm_client.generate_answer(query, docs, PromptStrategy.STRUCTURED)
    print(answer['answer'])

if __name__ == "__main__":
    main()