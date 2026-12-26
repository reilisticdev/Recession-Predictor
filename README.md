# US yield curve and recessions

A short Python script that plots the gap between 10-year and 2-year US Treasury yields against past recessions. When the gap falls below zero, the yield curve is "inverted", which many people read as a warning of a recession.

![Line chart of the yield gap from 2000 to 2026, with recessions shaded grey and inverted periods shaded red](yield_curve.png)

## What the chart shows

Data from 3 January 2000 to 24 December 2026, 6,748 trading days, of which 1,009 were below zero.

| Inverted | What came next |
|:--|:--|
| Most of February to December 2000 | Recession from April 2001 |
| On and off, January 2006 to June 2007 | Recession from January 2008 |
| Three days in August 2019 | Recession from March 2020, which began with COVID-19 |
| July 2022 to August 2024 | No recession recorded up to November 2026 |

So the signal is not a reliable predictor on its own: its longest warning in this period has not been followed by a recession. Despite the name of this repository, the script doesn't predict anything. It draws the history.

## Run it

You need Python 3 and an internet connection. No API key is needed.

```bash
git clone https://github.com/reilisticdev/Recession-Predictor.git
cd Recession-Predictor
pip install -r requirements.txt
python recession_bot.py
```

It downloads the latest data, saves `yield_curve.png` and opens the chart.

## Data

From [FRED](https://fred.stlouisfed.org), run by the Federal Reserve Bank of St. Louis: [`T10Y2Y`](https://fred.stlouisfed.org/series/T10Y2Y) (daily yield gap) and [`USREC`](https://fred.stlouisfed.org/series/USREC) (monthly recession marker).

This is a learning project, not financial advice.
