from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from tech.config import RETRIEVER_K


class Retriever:
    def __init__(self, vectorstore, llm):
        self.vectorstore = vectorstore
        self.llm = llm

    def chain(self) -> ConversationalRetrievalChain:
        memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
        )
        retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": RETRIEVER_K},
        )
        qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=retriever,
            memory=memory,
            get_chat_history=lambda h: h,
            return_source_documents=False,
        )
        return qa_chain
