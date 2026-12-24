# Zippto Night Owl

**Are late-night grocery orders making or losing money?**

## Links
- Live dashboard: https://zippto-night-owl-wxfhxgc96z7xsskivevmwz.streamlit.app/
- Report and CFO memo: [report.pdf](report.pdf)
- Analysis and queries: [zippto_analysis.ipynb](zippto_analysis.ipynb)

## Key findings (since 28 September 2026)
- Night orders lose ₹21.52 each; day orders earn ₹97.17 each.
- Hyderabad (−₹52.14) and Gurugram (−₹50.65) lose the most at night.
- Free delivery gave 14.86% more night orders per user, but total margin per user fell by ₹7.47 (before store cost).
- The extra ordering faded from 36.6% in week 1 to about 0% in week 8.

## Recommendation
Stop free night delivery, do not expand night delivery, pause nights in Gurugram and Hyderabad, and give Bengaluru and Mumbai 4 weeks to break even.

## Files
| File | Purpose |
|---|---|
| `zippto_analysis.ipynb` | Data cleaning, 12 questions and experiment analysis |
| `app.py` | Streamlit dashboard |
| `dashboard.parquet` | Cleaned data used by the dashboard |
| `requirements.txt` | Libraries for the dashboard |

## How to run
**Analysis:** open the notebook in Google Colab, choose Runtime → Run all, and upload the dataset zip when asked.

**Dashboard:** `pip install -r requirements.txt`, then `streamlit run app.py`

## Tools
Python, DuckDB (SQL), pandas, SciPy and Streamlit. An AI assistant (Claude) helped with code and writing; see the AI judgment section of the report.
