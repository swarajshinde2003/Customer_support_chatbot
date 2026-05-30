# from langchain_classic.chains import RetrievalQA
# class Retriever:
#     def __init__(self, vectorstore, llm):
#         self.vectorstore = vectorstore
#         self.llm = llm
    
#     def chain(self):
#         retriever = self.vectorstore.as_retriever(
#             search_type="similarity",
#             search_kwargs={"k": 3}
#         )

#         qa_chain = RetrievalQA.from_chain_type(
#             llm=self.llm,
#             retriever=retriever,
#             return_source_documents=True
#         )

#         return qa_chain

from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory

class Retriever:
    def __init__(self, vectorstore, llm):
        self.vectorstore = vectorstore
        self.llm = llm
    
    def chain(self):
        # Correct: return_messages=True
        memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vectorstore.as_retriever(),
            memory=memory,
            get_chat_history=lambda h: h,
            return_source_documents=False
        )

        return qa_chain
