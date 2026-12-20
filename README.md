# CityGuide AI

An AI-powered travel assistant and REST API built with **FastAPI** and **LangChain**, designed to answer city questions and generate weather-aware itineraries grounded in external APIs.

## Features

- **Tool-Calling AI Agent (`ask_cityguide`)**: Configured with a grounded system prompt that discourages invented attractions, fabricated API responses, or unverified opening hours.
- **Real-World Data Services**:
  - **Geocoding**: Resolves city names to latitude/longitude via Nominatim.
  - **Places Discovery**: Queries Wikidata SPARQL for entities with coordinates and descriptions.
  - **Weather & Forecasts**: Fetches current conditions and a 3-day daily forecast via Open-Meteo.
- **Agent Middleware & Logging**: `AgentLoggingMiddleware` logs agent start/end, LLM invocations, requested tool arguments, tool durations, and exceptions to both `stdout` and `cityguide.log`.
- **REST Endpoints**: Dedicated FastAPI routers for chat, location, places, and weather.

## Architecture

```text
Client
  │
  ▼
FastAPI App (cityguideai)
  ├── /api/chat/ask   ──▶ LangChain Agent (Groq via get_llm)
  │                        ├── location_tool  ──▶ Nominatim
  │                        ├── places_tool    ──▶ Wikidata SPARQL
  │                        └── weather_tool   ──▶ Open-Meteo (via coordinates)
  ├── /api/location/
  ├── /api/places/
  └── /api/weather/