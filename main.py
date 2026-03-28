import yfinance as yf
from fastapi import FastAPI

app = FastAPI()

@app.get('/download_ticker/{ticker}')
def download_ticker(ticker):
    data = yf.download(ticker)
    data.to_csv('data.csv')

    return 'success'
