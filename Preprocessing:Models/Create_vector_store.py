#generate the vector store
import os
from pinecone import Pinecone, ServerlessSpec
from openai import OpenAI
import pymupdf


doc = pymupdf.open("FILE_PATH.pdf")
# Concatenate the text from all pages
all_text = "\n".join(page.get_text() for page in doc)

# Split the string into segments.
segments = all_text.split("BREAK")

# Clean up segments by stripping whitespace and removing empty segments.
segments = [seg.strip() for seg in segments if seg.strip()]

pc = Pinecone(api_key='pcsk_qSLce_JTFSKgxVASiT2oGxES1Webo5f4s1n9tubdzCGqQP6tZb7zkcy4W5bsAJMMsskuS')

# Define index name and embedding dimension
index_name = "mm-chatbot"
embedding_dimension = 1536

# List existing indexes
indexes = pc.list_indexes().names()

# Create the index
if index_name not in indexes:
    print(f"Creating index: {index_name}")
    pc.create_index(
        name=index_name,
        dimension=embedding_dimension,
        metric='cosine',
        spec=ServerlessSpec(
            cloud='aws',
            region='us-east-1'
        )
    )

# Connect to index
index = pc.Index(index_name)

# Define a set of strings to vectorize
texts = segments

client = OpenAI(
    api_key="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",
    )

# Function to retrieve an embedding from OpenAI for a given string.
def get_embedding(text):
    response = client.embeddings.create(
        input=[text],
        model="text-embedding-ada-002"
    )

    return response.data[0].embedding

# Compute embeddings for each text
embeddings = [get_embedding(text) for text in texts]

# Prepare data for upserting into Pinecone
upsert_data = [(str(i), embedding, {"text": text}) for i, (text, embedding) in enumerate(zip(texts, embeddings))]

for i in range(0, 12):
  index.upsert(vectors=upsert_data[i*100:i*100+100])
index.upsert(vectors=upsert_data[1200:])

