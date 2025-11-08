import pytest
from api_target.target_api_eod import TargetApiEOD

@pytest.mark.parametrize("symbol", [("AAPL,MSFT"), ("AMZN,BABA,JPM")])
def test_eod_schema_validation(symbol):
    api_eod = TargetApiEOD()
    api_eod.get_eod_data(symbol).json_schema_should_be_valid()