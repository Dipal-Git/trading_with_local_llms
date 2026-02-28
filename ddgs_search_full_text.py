from ddgs import DDGS
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

from summaries_summary_prompt import summaries_summary_template
from summary_prompt import news_summary_template

model = OllamaLLM(model = "llama3.2")
# Initialize the DDGS object
ddgs = DDGS()

class SearchNews:
    @classmethod
    def get_news(cls, company_name: str):

        keywords = f"Latest news about {company_name} company"

        # Get the first 5 search results
        results: list[dict[str, Any]] = ddgs.text(keywords, max_results=5)

        return results
    @classmethod
    def get_summary_news(cls, company_name: str):
        all_news = cls.get_news(company_name)
        for n in all_news:
            news = n['body']

            template: str = news_summary_template
            prompt = ChatPromptTemplate.from_template(template)
            chain = prompt | model
            result = chain.invoke({"news",news})
        return result

    @classmethod
    def get_final_summary_news(cls, company_name: str):
        all_summary = cls.get_summary_news(company_name)
        template: str = summaries_summary_template
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | model
        result = chain.invoke({"all_summary",all_summary})
        return result