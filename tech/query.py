import os
from langchain_core.runnables import RunnableConfig


class query:
    def __init__(self, qa_chain, question: str):
        self.qa_chain = qa_chain
        self.question = question

    def response(self) -> str:
        config = RunnableConfig(
            run_name="customer-support-rag",
            tags=["customer-support", "pinecone"],
            metadata={
                "project": os.getenv("LANGCHAIN_PROJECT", "customer-support-chatbot"),
                "vector_store": "pinecone",
            },
        )
        result = self.qa_chain.invoke(
            {"question": self.question, "chat_history": []},
            config=config,
        )
        return result["answer"]
        