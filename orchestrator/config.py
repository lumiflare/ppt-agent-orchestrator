"""
Configuration Module for PPT Orchestrator
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configuration class for the PPT orchestrator"""
    
    # API Keys
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    SEARCH_API_KEY = os.getenv("SEARCH_API_KEY")
    SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")
    
    # Agent Configuration
    RESEARCH_AGENT_MODEL = os.getenv("RESEARCH_AGENT_MODEL", "claude-sonnet-4")
    ORGANIZER_AGENT_MODEL = os.getenv("ORGANIZER_AGENT_MODEL", "claude-sonnet-4")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "4096"))
    
    # Output Configuration
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./output")
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "./ppt_orchestrator.log")
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY is required. Set it in .env file.")
        
        # Search API is optional (fallback to mock data)
        if not cls.SEARCH_API_KEY:
            print("⚠️  Warning: SEARCH_API_KEY not set. Using mock search data.")
        
        return True


if __name__ == "__main__":
    # Test configuration
    try:
        Config.validate()
        print("✅ Configuration valid")
        print(f"   Model: {Config.RESEARCH_AGENT_MODEL}")
        print(f"   Output: {Config.OUTPUT_DIR}")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
