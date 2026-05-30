from langchain_community.document_loaders import PyPDFLoader

class PdfLoader:
    def __init__(self, file_path  : str):
        self.file_path = file_path
    def pdf_loads(self):
        loader = PyPDFLoader(self.file_path)
        docs = loader.load()
        return docs

# method = PdfLoader("F:\GEN_AI_PROJECT\Customer_support_chatbot\data\Farmer_Support_QA.pdf")
# response = method.pdf_loads()
# print(response)