from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

class Embeds:
    def __init__(self ,vector_file_path : str= r"F:\GEN_AI_PROJECT\Customer_support_chatbot\vectors\faiss_index" ):
        self.vector_file_path = vector_file_path
    
    def load_vec(self):
        embeddings = HuggingFaceEmbeddings()
        vectorstore = FAISS.load_local(self.vector_file_path,
                                       embeddings,
                                       allow_dangerous_deserialization=True)
        return vectorstore
