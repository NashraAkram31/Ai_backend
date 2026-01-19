from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM

# 1. Load text file
loader = TextLoader("train_text.txt")
documents = loader.load()

# 2. Split text
splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = splitter.split_documents(documents)

# 3. Create vector store
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma.from_documents(docs, embeddings)

# 4. Retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# 5. LLM
llm = OllamaLLM(model="gemma3:1b")
def hybrid_rag(question):
    results = retriever.invoke(question)

    if results:
        context = "\n\n".join([doc.page_content for doc in results])
        prompt = f"""You are a highly knowledgeable AI assistant. 
        Below is some context that may or may not be useful:

        {context}

        Question: {question}

        Rules:
        - If the context directly answers the question, use it.  
        - If the context does NOT answer the question, IGNORE it and answer from your own world knowledge.  
        - You must ALWAYS give a meaningful answer.  
        - NEVER say "I don't know".  

        Final Answer:"""
        answer = llm.invoke(prompt)
    else:
        answer = llm.invoke(question)

    # ✅ Fallback: agar model "I don't know" bole to dubara knowledge-only prompt bhejo
    if "i don't know" in answer.lower():
        answer = llm.invoke(f"""Answer the following question using your own knowledge only. 
        Do NOT say "I don't know".  

        Question: {question}
        Final Answer:""")
    
    return answer


# 7. Test
