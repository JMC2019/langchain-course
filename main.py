
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


load_dotenv()


def main():
    print("Hello from langchain-course!")
    
    information = "This is a test of the LangChain course."
    
    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """   

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatOllama(model="gemma3:4b", temperature=0, base_url="http://127.0.0.1:11434",)
    chain = summary_prompt_template | llm
    result = chain.invoke(input={"information": information})
    print(result.content)


if __name__ == "__main__":
    main()
