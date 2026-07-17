from langchain_openai import OpenAIEmbeddings
from backend.config import OPENAI_API_KEY

embeddings = OpenAIEmbeddings(
    openai_api_key=OPENAI_API_KEY,
    model="text-embedding-3-small"
)