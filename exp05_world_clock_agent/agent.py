from google.adk.agents.llm_agent import Agent
from datetime import datetime
from zoneinfo import ZoneInfo,  ZoneInfoNotFoundError


def get_current_time(time_zone: str) -> dict:
    """Get the current date and time in a specified IANA time zone.

    Use this whenever the user asks what time or date it is somewhere.

    Args:
        time_zone: IANA time zone name, e.g. "America/New_York", "Europe/London".

    Returns:
        A dict with status ("success" or "error") and either date/time/weekday or an error_message.
    """
    try:
        tz = ZoneInfo(time_zone)
    except (ZoneInfoNotFoundError, ValueError):
        return {"status": "error",
                "error_message": f"Unknown time zone: {time_zone}. Please provide a valid IANA time zone."}
    now = datetime.now(tz)
    return {"status": "success",
            "time_zone": time_zone,
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "weekday": now.strftime("%A")}



root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='tells the current date and time anywhere in the world.',
    instruction=(
        'You tell users the current date and time in any city or country.' \
        'Translate place names into IANA time zones yourself (eg. Mumbai -> Asia/Kolkata, New York -> America/New_York, London -> Europe/London) and call get_current_time.' \
        'if it returns an error, explain the problem and ask user to clarify.'
    ),
    tools=[get_current_time],
)
