
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
TEST_DATA_DIR = BASE_DIR / "test_data"


def load_test_data(filename):

    file_path = TEST_DATA_DIR / filename

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)
