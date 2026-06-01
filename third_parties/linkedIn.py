import os
import requests
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

api_key = os.environ.get("RAPIDAI_API_KEY")
host = "linkedin-api8.p.rapidapi.com"

headers = {
    "X-RapidAPI-Key": api_key,
    "X-RapidAPI-Host": host,
}


def scrape_linkedin_profile(linkedin_username: str):
    """
    Fetch public profile data for a LinkedIn member via the RapidAPI LinkedIn endpoint.

    Args:
        linkedin_username (str): The LinkedIn username/slug of the target profile
                                 (e.g. "john-doe-123").

    Returns:
        dict: A dictionary containing the following keys:
            - first_name (str): Member's first name.
            - last_name (str): Member's last name.
            - profile_pic (str): URL of the member's profile picture.
            - summary (str): LinkedIn "About" section text.
            - headline (str): Professional headline shown under the name.
            - geo (dict): Location data (city, country, etc.).
            - position (list): List of current and past position objects.
    """
    url = "https://linkedin-api8.p.rapidapi.com/"
    querystring = {"username": linkedin_username}

    response = requests.get(url, headers=headers, params=querystring).json()

    return {
        "first_name": response["firstName"],
        "last_name": response["lastName"],
        "profile_pic": response["profilePicture"],
        "summary": response["summary"],
        "headline": response["headline"],
        "geo": response["geo"],
        "position": response["position"],
    }


def get_company_id(company_name: str):
    """
    Resolve a company's LinkedIn username to its internal numeric ID.

    Args:
        company_name (str): The LinkedIn username/slug of the company
                            (e.g. "adidas", "google").

    Returns:
        str | int: The numeric LinkedIn company ID on success, or the string
                   "Company not found" if the lookup fails.
    """
    url = "https://linkedin-api8.p.rapidapi.com/get-company-details"
    querystring = {"username": company_name}

    response = requests.get(url, headers=headers, params=querystring)

    try:
        return response.json()["data"]["id"]
    except TypeError:
        return "Company not found"


def get_company_employees(company_id: str):
    """
    Retrieve the list of employees associated with a LinkedIn company ID.

    Args:
        company_id (str | int): The numeric LinkedIn company ID returned by
                                `get_company_id()`.

    Returns:
        list[dict]: A list of employee objects, each containing profile
                    metadata such as name, username, and current positions.
    """
    url = "https://linkedin-api8.p.rapidapi.com/search-employees"
    querystring = {"companyId": str(company_id), "start": "0"}

    response = requests.get(url, headers=headers, params=querystring).json()
    return response["data"]["items"]


def fiter_employees(employee_ist: list, search_term: str):
    """
    Filter an employee list to those whose current job title contains a keyword.

    Args:
        employee_ist (list[dict]): Raw employee list returned by
                                   `get_company_employees()`.
        search_term (str): Case-sensitive substring to match against each
                           employee's current position title (e.g. "Manager").

    Returns:
        list[dict]: Subset of `employee_ist` where the current title contains
                    `search_term`. Returns an empty list if no matches are found.
    """
    lead_list = []

    for employee in employee_ist:
        title = employee["currentPositions"][0]["title"]
        if search_term in title:
            lead_list.append(employee)

    return lead_list
