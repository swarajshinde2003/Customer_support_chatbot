from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

class Vectors:
    def __init__(self , chunk , vector_file_path : str= r"F:\GEN_AI_PROJECT\Customer_support_chatbot\vectors\faiss_index" ):
        self.vector_file_path = vector_file_path
        self.chunk = chunk
    def embed(self):
        embedding = HuggingFaceEmbeddings()
        vectorstore = FAISS.from_documents(self.chunk , embedding)
        vectorstore.save_local(self.vector_file_path)                
    