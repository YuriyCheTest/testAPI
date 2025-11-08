import json
from typing import Dict, Any


def get_jsonschema(path_json_schema: str) -> Dict[str, Any]:
    with open(path_json_schema) as f:
        jsonschema = json.load(f)
    return jsonschema
