from datetime import datetime

from langchain.tools import tool


@tool
def get_week_day_tool() -> str:
    """
    Docstring for get_week_day

    :return: It returns the current day of the week
    :rtype: str
    """
    return datetime.now().strftime("%A")
