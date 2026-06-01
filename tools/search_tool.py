from dotenv import load_dotenv,find_dotenv
load_dotenv(find_dotenv(), override=True)
from langchain.serpapi import SerpAPIWrapper





class CustomSerpAPIWrapper(SerpAPIWrapper):
    def __init__(self):
        super(CustomSerpAPIWrapper, self).__init__()

    @staticmethod
    def _process_response(res: dict) -> str:
        """
        Extract the most relevant result string from a raw SerpAPI response.

        Checks response fields in priority order — answer box, sports results,
        knowledge graph, and organic results — and returns the first useful
        value found. Overrides the parent class to surface the result link
        from organic results rather than the snippet text.

        Args:
            res (dict): Raw JSON response dictionary returned by the SerpAPI.

        Returns:
            str: The extracted result string, or "No good search result found"
                 if no usable field is present.

        Raises:
            ValueError: If the SerpAPI response contains an "error" key.
        """
        if "error" in res.keys():
            raise ValueError(f"Got error from SerpAPI: {res['error']}")
        if "answer_box" in res.keys() and "answer" in res["answer_box"].keys():
            toret = res["answer_box"]["answer"]
        elif "answer_box" in res.keys() and "snippet" in res["answer_box"].keys():
            toret = res["answer_box"]["snippet"]
        elif (
            "answer_box" in res.keys()
            and "snippet_highlighted_words" in res["answer_box"].keys()
        ):
            toret = res["answer_box"]["snippet_highlighted_words"][0]
        elif (
            "sports_results" in res.keys()
            and "game_spotlight" in res["sports_results"].keys()
        ):
            toret = res["sports_results"]["game_spotlight"]
        elif (
            "knowledge_graph" in res.keys()
            and "description" in res["knowledge_graph"].keys()
        ):
            toret = res["knowledge_graph"]["description"]
        elif "snippet" in res["organic_results"][0].keys():
            toret = res["organic_results"][0]["link"]

        else:
            toret = "No good search result found"
        return toret


def get_profile_url(name: str):
    """
    Search Google for a person's LinkedIn profile URL via SerpAPI.

    Intended to be used as a LangChain Tool so an agent can resolve a
    person's name to a LinkedIn profile link.

    Args:
        name (str): The search query, typically a person's full name
                    (e.g. "Jane Doe LinkedIn").

    Returns:
        str: The URL of the most relevant search result, ideally the
             target person's LinkedIn profile page.
    """
    search = CustomSerpAPIWrapper()
    res = search.run(f"{name}")
    return res
