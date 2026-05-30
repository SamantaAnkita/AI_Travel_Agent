# from utils.db import connect_db

def format_results(results):

    if not results:
        return "No results found."

    formatted = ""

    for row in results:
        formatted += f"{row}\n"

    return formatted