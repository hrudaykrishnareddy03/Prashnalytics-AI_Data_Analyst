# Prashnalytics-AI Data Analyst


Upload a CSV file, ask a question in plain English, and get computed results, a chart and a short written summary.

**Live demo:** https://prashnalytics-aidataanalyst.streamlit.app/

## Features

- CSV upload with a preview of the first 10 rows and the dataset size
- Natural-language questions
- Totals and averages by category, shown as bar charts (top 20)
- Values over time, shown as line charts
- Dataset summary statistics
- Outlier detection using the three-standard-deviation rule
- A short written summary of the computed results

## How it works

```text
CSV + question
      |
      v
LLM (Groq) returns a plan: operation, group column, value column
      |
      v
Pandas runs a predefined operation  -->  Plotly chart
      |
      v
LLM summarizes the computed result
```

The LLM never writes or runs Python code. It only chooses from a fixed list of operations, and Pandas does the calculations. The model can still pick the wrong operation or column, or word the summary badly, so check the computed results.

| Operation | What it does | Chart |
|---|---|---|
| `summary` | Descriptive statistics for all columns | No |
| `groupby_sum` | Total of a numeric column per category | Bar |
| `groupby_mean` | Average of a numeric column per category | Bar |
| `trend` | Values sorted by date | Line |
| `anomalies` | Rows more than 3 standard deviations from the mean | No |

## Tech stack

- **Streamlit** for the web interface
- **Pandas** for calculations
- **Plotly** for charts
- **Groq API** with the `openai/gpt-oss-20b` model

## Project structure

```text
.
├── app.py                 # Application code
├── make_sample_data.py    # Creates a sample sales.csv
├── requirements.txt       # Dependencies
├── .gitignore
└── README.md
```

## Run locally

**1. Clone the repository**

```bash
git clone https://github.com/hrudaykrishnareddy03/QueryLens-AI-Data-Analyst.git
cd QueryLens-AI-Data-Analyst
```

**2. Create and activate a virtual environment** (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\activate
```

On macOS or Linux, use `source .venv/bin/activate`.

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Add your Groq API key**

Get a key from [console.groq.com](https://console.groq.com), then create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never commit this file.

**5. Start the app**

```bash
streamlit run app.py
```

## Try it with sample data

```bash
python make_sample_data.py
```

This creates `sales.csv` with 500 synthetic orders, including three planted revenue outliers. Upload it and ask:

- Which category has the highest revenue?
- What is the average revenue by region?
- How has revenue changed over time?

## Deploy on Streamlit Community Cloud

1. Push the repository to GitHub.
2. On [share.streamlit.io](https://share.streamlit.io), create an app with branch `main` and file `app.py`.
3. Under **Advanced settings**, add `GROQ_API_KEY` to **Secrets**.
4. Deploy.

## Privacy

Your question, column names and computed results are sent to Groq. Results can include rows from your file. Do not upload sensitive or personal data.

## Limitations

- Each question is answered on its own, with no conversation history.
- Only the five operations above are supported.
- Outlier questions can fail with "Invalid column selected" because the code requires a group column.
- Trends plot individual rows and do not add them up by day or month.
- The outlier rule suits roughly normal data and will not catch every anomaly.
- Groq's free plan has rate limits.

## Possible improvements

- Fix outlier detection when no group column is given
- Add monthly and weekly aggregation for trends
- Add filters and row counts
- Add tests with known answers

## Acknowledgement

Based on Aman Kharwal's tutorial, "Build an AI Data Analyst That Turns CSV Files into Insights". This version uses the Groq API in place of a local Ollama model.