from chromadb import Client

client = Client()
collection = client.get_or_create_collection("company_memory")

def store_company_analysis(company, text):
    collection.add(
        documents=[text],
        metadatas=[{"company": company}],
        ids=[company]
    )

def search_company_memory(query):
    return collection.query(query_texts=[query], n_results=3)
