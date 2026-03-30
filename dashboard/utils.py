import pandas as pd

def load_flight_data():
    file_path = r"D:\Codes\django-plotly-integration\data\VNPR-VNKT_HALF_samim.txt"

    df = pd.read_csv(
        file_path,
        sep="|",
        engine="python",
        on_bad_lines="skip",
    )

    #clean the columns names
    df.columns = df.columns.str.strip()
    return df

def clean_columns(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(",", "", regex=False)
        .str.replace("__", "_", regex=False)
        .str.replace(" ", "", regex=False)
    )
    return df
