from dotenv import load_dotenv
load_dotenv()

from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI

openai_client = OpenAI()

# Embedding model

embedding_model = OpenAIEmbeddings(
    model = "text-embedding-3-small"
)

vector_db = QdrantVectorStore.from_existing_collection(
    url= "localhost:6333",
    collection_name="sidonweb-docs",
    embedding=embedding_model
)

# Take user query
user_query = input("Enter your question about sidonweb: ")

# Perform similarity search in the vector database
search_results = vector_db.similarity_search(query = user_query)

context = "\n\n\n".join([f"Page Content: {result.page_content}\nPage Number:{result.metadata['page_label']}\nFile Location: {result.metadata['source']}" for result in search_results])

SYSTEM_PROMPT = f"""
You are a helpful assistant that answers questions based on the following context:
{context}
"""

openai_response = openai_client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ])

print(f"🤖: {openai_response.choices[0].message.content}")