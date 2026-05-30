
class query:
    def __init__(self, qa_chain , question: str):
        self.qa_chain  = qa_chain
        self.question = question
    
    # def response(self):
    #     output = self.qa_chain.invoke({"query" : self.question})
    #     return output["result"]
    
    def response(self):
        history = []
        while True:
            query = self.question
            if query.lower() in ["quit" , "exit" , "bye"]:
                print("Answer : Goodbye !")
                break
            
            result = self.qa_chain({"question" : query} , {"chat_history" : history})
            history.append({query, result["answer"]})
            return result["answer"] 
        