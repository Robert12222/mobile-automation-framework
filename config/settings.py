import os
from pathlib import Path
from dotenv import load_dotenv


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Settings:

    APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL")

    PLATFORM_NAME = os.getenv("PLATFORM_NAME")
    AUTOMATION_NAME = os.getenv("AUTOMATION_NAME")
    DEVICE_NAME = os.getenv("DEVICE_NAME")
    DEVICE_UDID = os.getenv("DEVICE_UDID")
    PLATFORM_VERSION = os.getenv("PLATFORM_VERSION")

    APP_PACKAGE = os.getenv("APP_PACKAGE")
    APP_ACTIVITY = os.getenv("APP_ACTIVITY")

    NO_RESET = os.getenv("NO_RESET", "true").lower() == "true"

    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "20"))