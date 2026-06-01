
from langchain_core.prompts import PromptTemplate
from langchain_openai.chat_models import ChatOpenAI
from langchain.agents import initialize_agent,Tool,AgentType
from tools.search_tool import get_profile_url

def look_up(name: str) -> str:
    """
    Resolve a person's full name to their LinkedIn username using a LangChain agent.

    The agent performs a Google search via SerpAPI to find the person's LinkedIn
    profile URL, then extracts and returns the username segment from that URL.

    Args:
        name (str): Full name of the person to look up (e.g. "Jane Doe").

    Returns:
        str: The LinkedIn username/slug extracted from the profile URL
             (e.g. "jane-doe-456abc").
    """
    llm= ChatOpenAI(model="gpt-3.5-turbo-0125",temperature=0.1)

    template=""" Given the full name {name_of_person} I want you to get me a link to their LinkedIn profile page.
                Your answer should only contain a URL
    """
    #Declare tools for the agent to use
    agent_tools=Tool(name="Crawl google for linkedIn profile page",func=get_profile_url,description="useful for when you need to get the LinkedIn page URL")

    #Agent is made up of the llm,the tools we want to use and the agent type
    agent=initialize_agent(llm=llm,tools=[agent_tools],agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,verbose=True)

    #instantiate the prompt template with the input variables and the template
    prompt_template= PromptTemplate( input_variables= ["name_of_person"],template=template)



    #format the prompt to accept the name parameter as an argument
    linkedIn_profile_url= agent.run(prompt_template.format_prompt(name_of_person=name))


    linkedIn_username=linkedIn_profile_url.split("/")[4]

    return linkedIn_username


