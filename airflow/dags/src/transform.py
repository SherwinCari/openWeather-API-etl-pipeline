import pandas as pd

def transform_data(raw):
    df = pd.DataFrame(raw)

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit = "s", utc=True).dt.tz_convert("Asia/Manila").dt.tz_localize(None)

    df = df.drop_duplicates()

    return df

    