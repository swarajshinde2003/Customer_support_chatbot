from functools import lru_cache

from tech.load_vector import Embeds
from tech.model_loader import llm
from tech.retriever import Retriever
from tech.query import query


@lru_cache(maxsize=1)
def _build_chain():
    """Build and cache the QA chain once per process lifetime."""
    vectorstore = Embeds().load_vec()
    chain = Retriever(vectorstore, llm()).chain()
    return chain


class WorkFlow:
    def __init__(self, user_query: str):
        self.user_query = user_query

    def flow(self) -> str:
        chain = _build_chain()
        return query(chain, self.user_query).response()


if __name__ == "__main__":
    question = "What should a farmer do if an order is delayed?"
    workflow = WorkFlow(question)
    response = workflow.flow()
    print(response)
