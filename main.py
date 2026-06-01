from dotenv import load_dotenv,find_dotenv
load_dotenv(find_dotenv(), override=True)
from langchain_core.prompts import  PromptTemplate
from langchain_openai import ChatOpenAI
from langchain.chains import  LLMChain
from utils import scrape_linkedin_profile,get_company_employees,get_company_id,fiter_employees
from agents.linkedin_lookup_agent import look_up as linkedIn_lookup_agent



def lead_gen(company_name, search_term):
    """
    Orchestrate the lead generation pipeline for a given company.

    Looks up the company on LinkedIn, retrieves its employee list, filters
    employees whose job title contains `search_term`, then scrapes each
    lead's profile and generates a personalised ERP sales pitch via GPT.

    Args:
        company_name (str): The LinkedIn username/slug of the target company
                            (e.g. "adidas", "microsoft").
        search_term (str): Substring to match against employee job titles
                           (e.g. "Manager", "Director").

    Returns:
        str: GPT-generated sales pitch for the first matching lead,
             or the raw employee list if the filtering step is not yet active.
    """
    id = get_company_id(company_name=company_name)
    print("Company ID: ",id)
    employee_list = get_company_employees(company_id=id)
    print("Employee list retrieved")

    return employee_list


    leads = fiter_employees(employee_ist=employee_list, search_term=search_term)
    print("Leads generated")
    linkedIn_username=leads[0]["username"]



    # create a prompt template for the llm agent
    summary_prompt= """You are a sales representative for a new ERP company. Your job is to sell the ERP product to other businesses.
     Given the LinkedIn information {information} about a person,  I want you to:
     1. Create a short summary about that person
     2. Create a sales pitch to sell your ERP system to that person. Relate the pitch to the persons line of work and their current role in their company
    """
    


    summary_prompt_template=PromptTemplate(input_variables=["information"],template=summary_prompt)

    #instantiate the llm
    llm= ChatOpenAI(model="gpt-3.5-turbo-0125", temperature=0.5)

    #get linkedIn data
    linkedIn_data= scrape_linkedin_profile(linkedin_username=linkedIn_username)

    #Instatiate the chain
    chain= LLMChain(llm=llm, prompt= summary_prompt_template)


    #resp=chain.invoke({"information":linkedIn_data})
    resp=chain.run({"information":linkedIn_data})

    return resp


if __name__=="__main__":
    pass
    data=lead_gen(company_name="adidas",search_term="Manager")
    print(data)






