import pytest
from dotenv import load_dotenv
import os


@pytest.fixture(scope="session", autouse=True, name="correction_for_current_dir")
def load_env_vars() -> None:
    current_dir_correction = "../" if os.getcwd().split('\\')[-1] == 'tests' else ""
    load_dotenv(os.path.join(current_dir_correction,".env"))
    os.environ['CURRENT_DIR_CORRECTION'] = current_dir_correction


