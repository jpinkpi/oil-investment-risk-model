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

## Repository structure

```text
.
├── data/README.md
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

Expected files: `geo_data_0.csv`, `geo_data_1.csv` and `geo_data_2.csv`.

## Decision perspective

The best predictive model is not automatically the best investment. Region selection depends on expected profit and the full distribution of possible outcomes. This project therefore evaluates uncertainty explicitly instead of ranking regions only by average predicted reserves.

## Academic context

Developed as part of the TripleTen Data Science program and reorganized as a portfolio project by José Pablo Rivera Villa, an International Business and Trade student interested in quantitative decision-making.

## Data

The original educational datasets are not redistributed here. See `data/README.md` for the expected schema.
