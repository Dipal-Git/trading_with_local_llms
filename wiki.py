import wikipedia

class Wikipedia:
    @staticmethod
    def wikipedia_info(stock_name, ticker_name):
        wiki_content =  wikipedia.page(stock_name + " Company stock").content
        
        return stock_name, wiki_content
