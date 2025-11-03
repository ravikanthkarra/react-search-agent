from dotenv import load_dotenv

load_dotenv()

from langchain_classic import hub
from langchain_classic.agents import AgentExecutor
from langchain_classic.agents.react.agent import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4")
react_prompt = hub.pull("hwchase17/react")
agent = create_react_agent(
        llm=llm,
        prompt=react_prompt,
        tools=tools
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
chain = agent_executor

def main():
    # print("Hello from react-search-agent!")
    result = chain.invoke(
        input={"input":"search for 3 job postings for an Senior data engineer using Databricks in NY metropolitan area on linkedIn and list their details",}
    )
    print(result)

if __name__ == "__main__":
    main()
