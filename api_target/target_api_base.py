import os
from api.api import Api


class TargetApiBase(Api):

    def __init__(self):
        self._URL = os.getenv("TARGET_URL")
        self.access_key = os.getenv("ACCESS_KEY")
        self._ENDPOINT = ''
