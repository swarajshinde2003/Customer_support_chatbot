from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextSplit:
    def __init__(self , docs):
        self.docs = docs
    def text_splitter(self):
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size= 200,
            chunk_overlap=50 )
        chunk = text_splitter.split_documents(self.docs)
        return chunk
    