import allure
import requests
from jsonschema import validate
from typing import Dict
from helper.logger import get_logger
from helper.load import get_jsonschema

logger = get_logger("Class_Api")

class Api:
    """Main class to work with API"""
    _HEADERS = {'Content-Type': 'application/json; charset=utf-8'}
    _TIMEOUT = 10
    
    def __init__(self):
        self.response = None

    @allure.step("Send POST request")
    def post(self, url: str, endpoint: str, params: dict = None,
             json_body: dict = None):
        with allure.step(f"POST request to url: {url}{endpoint}"
                         f"\n request's body: \n {json_body}"):
            self.response = requests.post(url=f"{url}{endpoint}",
                                          headers=self._HEADERS,
                                          params=params,
                                          json=json_body,
                                          timeout=self._TIMEOUT)
        logger.info(f"response={self.response}, request_body={json_body}")
        return self

    @allure.step("Send PUT request")
    def put(self, url: str, endpoint: str, params: dict = None, json_body: dict = None):
        with allure.step(f"PUT request to url: {url}{endpoint}"
                         f"\n request's body: \n {json_body}"):
            self.response = requests.put(url=f"{url}{endpoint}",
                                         headers=self._HEADERS,
                                         params=params,
                                         json=json_body,
                                         timeout=self._TIMEOUT)
        logger.info(f"response={self.response}, request_body={json_body}")
        return self

    @allure.step("Send GET request")
    def get(self, url: str, endpoint: str, params: Dict):
        with allure.step(f"GET request to url: {url}{endpoint}"):
            self.response = requests.get(url=f"{url}{endpoint}",
                                         headers=self._HEADERS,
                                         timeout=self._TIMEOUT,
                                         params=params)
        logger.info(f"response={self.response}")
        return self

    @allure.step("Send DELETE request")
    def delete(self, url: str, endpoint: str):
        with allure.step(f"DELETE request to url: {url}{endpoint}"):
            self.response = requests.get(url=f"{url}{endpoint}",
                                         headers=self._HEADERS,
                                         timeout=self._TIMEOUT)
        logger.info(f"response={self.response}")
        return self

    @allure.step("Status code should be {expected_code}")
    def status_code_should_be(self, expected_code: int):
        actual_code = self.response.status_code
        assert expected_code == actual_code, f"\nExpected result: {expected_code} " \
                                             f"\nActual result: {actual_code}"
        return self

    @allure.step("json validation")
    def json_schema_should_be_valid(self, path_json_schema: str):
        json_schema = get_jsonschema(path_json_schema)
        validate(self.response.json(), json_schema)
        return self
