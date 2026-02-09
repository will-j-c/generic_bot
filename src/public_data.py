from kraken.futures import Market
import pandas as pd
import requests


class PublicData:
    def __init__(self, sandbox=False) -> None:
        self.client: Market = Market(sandbox=sandbox)

    def get_ohlc_df(self, tick_type: str, symbol: str, resolution: str) -> pd.DataFrame:
        """
        Retrieve the open, high, low, and close data for a specific symbol and
        resolution. Returns a time series pandas dataframe.

        - https://docs.kraken.com/api/docs/futures-api/charts/candles

        :param tick_type: The kind of data, based on ``mark``, ``spot``, or ``trade``
        :type tick_type: str
        :param symbol: The asset pair to get the ohlc for
        :type symbol: str
        :param resolution: The tick resolution, one of ``1m``. ``5m``, ``15m``,
            ``1h``, ``4h``, ``12h``, ``1d``, ``1w``
        :type resolution: str
        :return: A, ohlcv datafame with pandas Timestamp index
        :rtype: DataFrame
        """
        res: dict = self.client.get_ohlc(
            tick_type, symbol, resolution)  # type: ignore
        df = pd.DataFrame(res["candles"])
        df["time"] = pd.to_datetime(df["time"], unit="ms")
        df.index = df["time"]
        df.drop("time", axis=1, inplace=True)
        return df


if __name__ == "__main__":
    data = PublicData()
    print(data.get_ohlc_df(tick_type="trade", symbol="PI_XBTUSD", resolution="1h"))
