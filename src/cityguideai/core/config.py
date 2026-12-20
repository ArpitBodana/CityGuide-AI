from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    GROQ_API_KEY: str
    GROQ_MODEL: str
    GEMINI_API_KEY: str 
    GEMINI_MODEL: str
    OLLAMA_BASE_URL: str
    OLLAMA_MODEL: str
    APP_NAME: str 
    NOMINATIM_URL: str
    OVERPASS_URL: str
    WEATHER_URL: str
    WIKIDATA_URL:str 

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings= Settings()
