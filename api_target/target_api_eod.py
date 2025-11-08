import os
import allure

from .target_api_base import TargetApiBase


class TargetApiEOD(TargetApiBase):
    """Endpoint"""
    def __init__(self):
        super().__init__()
        self._ENDPOINT = '/eod'
        self._PATH_JSON_SCHEMA = os.path.join(os.getenv("CURRENT_DIR_CORRECTION"),'schemas/eod_schema.json')

    @allure.step(f'GET request to /eod')
    def get_eod_data(self, symbols: str):
        params = {
            "access_key": self.access_key,
            "symbols": symbols
        }
        return self.get(url=self._URL,
                        endpoint=self._ENDPOINT,
                        params=params)

    def json_schema_should_be_valid(self):
        """Check json is valid"""
        super().json_schema_should_be_valid(self._PATH_JSON_SCHEMA)
        return self
