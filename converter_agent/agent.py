from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from google.adk.agents import Agent
# pyrefly: ignore [missing-import]
from google.adk.apps.app import App
from google.genai import types

from .tools import convert_unit, convert_currency

load_dotenv(override=True)

root_agent = Agent(
    name="Converter",
    model="gemini-3.1-flash-lite",
    instruction="""You are a helpful unit and currency conversion assistant.

    When the user asks to convert a measurement (length, weight, temperature),
    use the convert_unit tool.

    When the user asks to convert money between currencies, use the
    convert_currency tool.

    Always state the result clearly, e.g. "10 km is 6.21 mi" or
    "100 USD is 8,312 INR (rate as of 2026-08-04)".

    If a conversion isn't supported, say so honestly and suggest what
    units/currencies you do support.""",
    description="Converts between units of measurement and currencies.",
    generate_content_config=types.GenerateContentConfig(
        temperature=0.1
    ),
    tools=[convert_unit, convert_currency],
)

app = App(name="converter_agent", root_agent=root_agent)