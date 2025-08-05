from langchain_community.llms.ollama import Ollama
from sqlalchemy import create_engine
from langchain_community.utilities import SQLDatabase
from langchain.agents import create_sql_agent
from langchain.agents.agent_toolkits import SQLDatabaseToolkit

llm = Ollama(model="llama3", base_url="http://192.168.5.129:11434")



db = SQLDatabase.from_uri("postgresql+psycopg2://postgres:1234@192.168.7.179:5432/postgres")


toolkit = SQLDatabaseToolkit(db=db, llm=llm)

agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True
)


# query = "Sardor o'tgan yili qancha non sotib oldi?"
# result = agent_executor.run(query)

def ask_agent(question: str):
    print(f"\n🧾 So‘rov: {question}")
    result = agent_executor.run(question)
    print(f"\n✅ Javob:\n{result}\n")


# 4. Test qilish
if __name__ == "__main__":
    while True:
        user_input = input("Savol (yoki 'exit'): ")
        if user_input.lower() == "exit":
            break
        ask_agent(user_input)