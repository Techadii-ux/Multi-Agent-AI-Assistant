from agents.data_agent import data_agent
from langchain_core.messages import HumanMessage

if __name__ == '__main__':

    # Here the SQL Prompt
    response1 = data_agent.invoke(
           {'messages':[HumanMessage(content="What are the different types of Payment Methods we have in our database")],
            "route_response":""}
    )

    # ETL prompt
    response2 = data_agent.invoke(
               {'messages':[HumanMessage(content="Extract character data from https://rickandmortyapi.com/api/character and  save it to data/extract folder in the csv folder")],
                "route_response":""}
    )
    print(response1["messages"][-1]["final_answer"])
    print("---------------------------------------------------")
    print(response2['messages'][-1]['messages'][-1].content[0]['text'])
    print("Here you go 🤖🚀")
