from tech.pdf_load import PdfLoader
from tech.text_split import TextSplit
from tech.create_vector import Vectors
from tech.load_vector import Embeds
from tech.model_loader import llm
from tech.retriever import Retriever
from tech.query import query

class WorkFlow:
    def __init__(self  , user_query):
        self.user_query = user_query
        
    def flow(self):
        method1 = PdfLoader(r"F:\GEN_AI_PROJECT\Customer_support_chatbot\data\Farmer_Support_QA.pdf")
        method2 = method1.pdf_loads()
        method3 = TextSplit(method2)
        method4 = method3.text_splitter()
        method5 = Vectors(method4)
        method6 = method5.embed()
        method7 = Embeds()
        method8 = method7.load_vec()
        # llm = llm
        method9 = Retriever(method8 , llm())
        method10 = method9.chain()
        method11 = query(method10 , self.user_query)
        method12 = method11.response()
        return method12


if __name__ == "__main__":
    question = "What should a farmer do if an order is delayed?"
    workflow = WorkFlow(question)
    response = workflow.flow()
    print(response)
