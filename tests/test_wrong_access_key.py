import pytest
import api_target


@pytest.mark.parametrize("wrong_access_key, symbols", [("1wrongkey1", "AAPL")])
def test_wrong_access_key(wrong_access_key, symbols):
    api_eod = api_target.TargetApiEOD()
    api_eod.access_key = wrong_access_key
    api_eod.get_eod_data(symbols).status_code_should_be(401)