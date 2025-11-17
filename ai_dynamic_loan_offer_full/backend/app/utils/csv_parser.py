import pandas as pd
from io import StringIO, BytesIO

def parse_csv_bytes(bytes_content):
    try:
        s = bytes_content.decode('utf-8')
    except:
        s = bytes_content.decode('latin-1')
    df = pd.read_csv(StringIO(s))
    return df
