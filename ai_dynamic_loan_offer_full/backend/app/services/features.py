import pandas as pd
from app.utils.csv_parser import parse_csv_bytes

def extract_features_from_bytes(bytes_content):
    try:
        df = parse_csv_bytes(bytes_content)
    except Exception as e:
        return {'median_monthly_income':0.0,'monthly_expense_std':0.0,'txn_count':0}
    if 'date' not in df.columns or 'amount' not in df.columns:
        return {'median_monthly_income':0.0,'monthly_expense_std':0.0,'txn_count':len(df)}
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna(subset=['date'])
    if df.empty:
        return {'median_monthly_income':0.0,'monthly_expense_std':0.0,'txn_count':0}
    df['month'] = df['date'].dt.to_period('M')
    monthly = df.groupby('month')['amount'].sum()
    income = float(monthly[monthly>0].median()) if not monthly.empty else 0.0
    expense_std = float(monthly.std()) if not monthly.empty else 0.0
    return {'median_monthly_income':income,'monthly_expense_std':expense_std,'txn_count':int(len(df))}
