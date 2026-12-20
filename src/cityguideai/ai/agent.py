from langchain_groq import ChatGroq

from langchain.agents import create_agent

from cityguideai.ai.middleware import AgentLoggingMiddleware
from cityguideai.core.config import settings

from cityguideai.ai.prompts import cityguide_prompt

from cityguideai.tools.location_tool import location_tool
from cityguideai.tools.places_tool import places_tool
from cityguideai.tools.weather_tool import weather_tool
from cityguideai.ai.llms import get_llm


llm = get_llm("groq")

# Register tools

tools = [

    location_tool,

    places_tool,

    weather_tool

]

# Initialize middleware
middleware = [
    AgentLoggingMiddleware()
]


system_message = cityguide_prompt.messages[0].prompt.template
# Create agent

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_message,
    middleware=middleware
)


# Agent execution function

def ask_cityguide(city: str, question: str):

    prompt = cityguide_prompt.invoke({

        "city": city,

        "question": question

    })

    result = agent.invoke({

        "messages": [

            {

                "role": "user",

                "content": prompt.messages[-1].content

            }

        ]

    })

    return result["messages"][-1].content