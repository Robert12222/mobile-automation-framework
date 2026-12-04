import os
from pathlib import Path
from dotenv import load_dotenv


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Settings:

    # Appium server configuration
    APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL")

    # Device configuration
    PLATFORM_NAME = os.getenv("PLATFORM_NAME")
    AUTOMATION_NAME = os.getenv("AUTOMATION_NAME")
    DEVICE_NAME = os.getenv("DEVICE_NAME")
    DEVICE_UDID = os.getenv("DEVICE_UDID")
    PLATFORM_VERSION = os.getenv("PLATFORM_VERSION")

    # Parallel execution configuration
    DEVICE_UDIDS = [
        udid.strip()
        for udid in os.getenv("DEVICE_UDIDS", "").split(",")
        if udid.strip()
    ]

    SYSTEM_PORT = int(os.getenv("SYSTEM_PORT", "8200"))

    # Application configuration
    APP_PACKAGE = os.getenv("APP_PACKAGE")
    APP_ACTIVITY = os.getenv("APP_ACTIVITY")

    # Session configuration
    NO_RESET = os.getenv("NO_RESET", "true").lower() == "true"

    # Wait configuration
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "20"))