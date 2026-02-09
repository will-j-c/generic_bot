from kraken.futures import Market
import pandas as pd
from .context import PublicData
from .json import ohlc

# Test that the class initialise at expected
def test_init():
    public_data = PublicData()
    assert isinstance(public_data, PublicData)

# Mock test receipt of a json and returning a correct df
def test_get_ohlc(monkeypatch):
    public_data = PublicData()

    def mock_get(*args, **kwargs):
        return ohlc
    
    def create_mock_df():
        df = pd.DataFrame(ohlc["candles"])
        df["time"] = pd.to_datetime(df["time"], unit="ms")
        df.index = df["time"]
        df.drop("time", axis=1, inplace=True)
        return df
    
    monkeypatch.setattr(Market, "get_ohlc", mock_get)

    result = public_data.get_ohlc_df("spot", "PI_XBTUSD", "1d")
    assert result.equals(create_mock_df())
