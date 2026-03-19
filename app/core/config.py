"""Centralized application settings for WeVault."""

from functools import lru_cache
from typing import Literal
from typing import Annotated

from pydantic import BaseModel, Field, field_validator, model_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class BaseEnvSettings(BaseSettings):
    """Base settings source shared by all config groups."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


class AppSettings(BaseEnvSettings):
    """Application runtime settings."""

    name: str = Field(default="WeVault", alias="APP_NAME")
    env: Literal["dev", "test", "prod"] = Field(default="dev", alias="APP_ENV")
    host: str = Field(default="0.0.0.0", alias="APP_HOST")
    port: int = Field(default=8000, alias="APP_PORT", ge=1, le=65535)
    debug: bool = Field(default=True, alias="APP_DEBUG")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")


class LLMSettings(BaseEnvSettings):
    """LLM provider settings reserved for future model integration."""

    provider: str = Field(default="openai_compatible", alias="LLM_PROVIDER")
    base_url: str = Field(default="", alias="LLM_BASE_URL")
    api_key: str = Field(default="", alias="LLM_API_KEY")
    model: str = Field(default="", alias="LLM_MODEL")
    temperature: float = Field(default=0.2, alias="LLM_TEMPERATURE", ge=0.0, le=2.0)
    max_tokens: int = Field(default=4096, alias="LLM_MAX_TOKENS", gt=0)
    timeout: int = Field(default=60, alias="LLM_TIMEOUT", gt=0)
    stream: bool = Field(default=True, alias="LLM_STREAM")

    @model_validator(mode="after")
    def validate_provider_requirements(self) -> "LLMSettings":
        if self.provider:
            missing_fields = []
            if not self.base_url.strip():
                missing_fields.append("LLM_BASE_URL")
            if not self.api_key.strip():
                missing_fields.append("LLM_API_KEY")
            if not self.model.strip():
                missing_fields.append("LLM_MODEL")
            if missing_fields:
                missing = ", ".join(missing_fields)
                raise ValueError(
                    f"LLM provider is enabled, but required fields are missing: {missing}"
                )
        return self


class DatabaseSettings(BaseEnvSettings):
    """Database connection settings."""

    url: str = Field(default="sqlite:///./wevault.db", alias="DATABASE_URL", min_length=1)

    @field_validator("url")
    @classmethod
    def validate_database_url(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("DATABASE_URL must not be empty.")
        return value


class SessionSettings(BaseEnvSettings):
    """Session and memory persistence settings reserved for future tasks."""

    backend: str = Field(default="sqlite", alias="SESSION_BACKEND")
    session_table: str = Field(default="chat_sessions", alias="SESSION_TABLE")
    message_table: str = Field(default="chat_messages", alias="MESSAGE_TABLE")


class FeatureSettings(BaseEnvSettings):
    """Feature flags for future agent and graph modules."""

    default_agent_mode: str = Field(default="chat", alias="DEFAULT_AGENT_MODE")
    enable_graph: bool = Field(default=True, alias="ENABLE_GRAPH")
    enable_sql_tool: bool = Field(default=False, alias="ENABLE_SQL_TOOL")


class CORSSettings(BaseEnvSettings):
    """CORS settings consumed by future middleware wiring."""

    allow_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["*"], alias="CORS_ALLOW_ORIGINS"
    )
    allow_credentials: bool = Field(default=True, alias="CORS_ALLOW_CREDENTIALS")
    allow_methods: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["*"], alias="CORS_ALLOW_METHODS"
    )
    allow_headers: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["*"], alias="CORS_ALLOW_HEADERS"
    )

    @field_validator("allow_origins", "allow_methods", "allow_headers", mode="before")
    @classmethod
    def split_csv(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, list):
            return value
        return [item.strip() for item in value.split(",") if item.strip()]


class Settings(BaseModel):
    """Grouped settings object used across the application."""

    app: AppSettings
    llm: LLMSettings
    database: DatabaseSettings
    session: SessionSettings
    features: FeatureSettings
    cors: CORSSettings


@lru_cache
def get_settings() -> Settings:
    """Return a cached settings object to avoid repeated env parsing."""

    return Settings(
        app=AppSettings(),
        llm=LLMSettings(),
        database=DatabaseSettings(),
        session=SessionSettings(),
        features=FeatureSettings(),
        cors=CORSSettings(),
    )
