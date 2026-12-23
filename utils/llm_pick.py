from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

def pick_llm(Level : str):

    if Level.lower() == "low":
        llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0
        )   
    elif Level.lower() == "medium":
        llm =  ChatGroq(
            model="qwen/qwen3.8-27b",
            temperature=0
        )
    elif Level.lower() == "high":
        llm =  ChatGoogleGenerativeAI(
            model='gemini-3.5-flash-lite'
            
        )
    else:
        raise ValueError("Invalid level")
    
    return llm

if __name__ == '__main__':
    llm_obj = pick_llm("low")
    print(llm_obj.invoke("What is the capital of France ?"))
    # llm = pick_llm("medium")

    # response = llm.invoke(
    #     "Return only this SQL query without markdown: "
    #     "SELECT * FROM payments LIMIT 10;"
    # )

    # print(repr(response.content))