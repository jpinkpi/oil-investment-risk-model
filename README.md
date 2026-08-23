# Oil Investment Risk Model

Data-driven investment analysis for selecting the most attractive oil-development region. The project combines reserve prediction with profitability simulation and downside-risk estimation.

## Business question

Given three candidate regions, a fixed exploration budget and a limited number of wells that can be developed, which region offers the best expected profit without exceeding the accepted loss-risk threshold?

## Approach

- Train one linear-regression model per region to estimate well reserves.
- Evaluate predictive error with RMSE.
- Rank candidate wells by predicted reserves.
- Translate predicted selection into realized revenue using actual reserves.
- Use bootstrap simulation to estimate expected profit, a 95% confidence interval and probability of loss.

## Verified results

The pipeline was executed against the three regional datasets on August 22, 2026.

| Region | RMSE | Expected profit (USD) | 95% confidence interval (USD) | Loss risk | Eligible |
|---|---:|---:|---:|---:|:---:|
| 1 | 37.757 | $4,133,525 | -$944,616 to $9,282,041 | 4.5% | No |
| 2 | 0.890 | $4,520,613 | $700,099 to $8,595,311 | 1.2% | Yes |
| 3 | 40.146 | $3,854,953 | -$1,303,059 to $9,825,105 | 9.0% | No |

**Recommendation:** Region 2. It is the only region below the maximum accepted loss-risk threshold of 2.5%, while also producing the highest estimated profit.

The result illustrates an important decision principle: the region with an attractive average outcome is not necessarily investable unless its downside risk is also acceptable.

## Repository structure

```text
.
├── data/
│   ├── geo_data_0.csv
│   ├── geo_data_1.csv
│   ├── geo_data_2.csv
│   └── README.md
├── src/analyze.py
├── requirements.txt
└── README.md
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/analyze.py --data-dir data
```

## Decision perspective

The best predictive model is not automatically the best investment. Region selection depends on expected profit and the full distribution of possible outcomes. This project therefore evaluates uncertainty explicitly instead of ranking regions only by average predicted reserves.

## Academic context

Developed as part of the TripleTen Data Science program and reorganized as a portfolio project by José Pablo Rivera Villa, an International Business and Trade student interested in quantitative decision-making.

## Data

The repository currently includes the three educational datasets required to reproduce the analysis. Their use is limited to this academic portfolio context; redistribution rights should be confirmed with the original provider.
