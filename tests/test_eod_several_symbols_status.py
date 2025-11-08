import pytest
from api_target.target_api_eod import TargetApiEOD

@pytest.mark.parametrize("symbol", [("AAPL","MSFT"), ("AMZN","BABA","JPM")])
def test_eod_AAPL(symbol):
    api_eod = TargetApiEOD()
    api_eod.get_eod_data(symbol).status_code_should_be(200)
