# The `.xs()` (Cross Section) method is used to select data from a **MultiIndex** DataFrame or Series by specifying a particular level.

# Syntax

# DataFrame.xs(key, level=None, axis=0)

# key : Label to select.
# level (optional)* : The level of the MultiIndex to search.
# axis (optional)* : `0` for rows (default), `1` for columns.
import yfinance as yf
from datetime import datetime, timedelta

end_date = datetime.today()
start_date = end_date - timedelta(days=3*365)
indian_tickers = ["HDFCBANK.NS","ICICIBANK.NS"]       

df = yf.download(indian_tickers, start=start_date, end=end_date)

print(f'\ndf columns: {df.columns}')

hdfc = df.xs('HDFCBANK.NS', level='Ticker', axis=1)
print(f'\nHDFC columns: {hdfc.columns}')


