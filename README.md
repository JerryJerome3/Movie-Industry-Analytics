# Movie Industry Data Analysis and Revenue Prediction

## Live Application

[Launch the Movie Revenue Predictor](https://movie-revenue-predictor.streamlit.app)

An interactive machine learning application for
predicting movie box-office revenue, evaluating
financial scenarios, estimating profitability,
calculating ROI, and determining break-even revenue.

Built with Python, scikit-learn, pandas, and
Streamlit. Deployed on Streamlit Community Cloud.

Predictions are estimates and do not guarantee
actual financial performance.

## Project Overview

An end-to-end data science and machine learning
project focused on analyzing motion picture financial
performance and predicting box-office revenue using
production characteristics and historical talent data.

## Objectives

- Analyze movie budgets, revenue, profitability and ROI.
- Identify factors associated with box-office performance.
- Evaluate historical actor and director performance.
- Develop and compare machine learning models.
- Evaluate forecasting performance using chronological
  validation.

## Dataset

TMDB 5000 Movies Dataset (Kaggle).

The original movie dataset contains 4,803 records.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Google Colab

## Project Methodology

1. Data cleaning and preprocessing
2. Exploratory data analysis
3. Financial performance analysis
4. Feature engineering
5. Machine learning model development
6. Hyperparameter optimization
7. Historical actor and director feature engineering
8. Chronological validation
9. Prediction error and bias analysis
10. Model export and verification

## Final Model

Historical Gradient Boosting Regressor

- Predictive features: 33
- Training movies: 2,056
- Chronological validation movies: 515

## Model Performance

| Metric | Log Scale | Dollar Scale |
|---|---:|---:|
| R-squared | 0.5336 | 0.4677 |
| MAE | 0.9268 | $89.18M |
| RMSE | 1.2880 | $175.35M |
| Median Absolute Error | 0.6710 | $36.40M |

## Key Findings

- Production budget accounted for 58.42% of
  model feature importance.
- Cast size and crew size were important predictors.
- Historical actor and director features improved
  chronological validation performance.
- Historical features reduced MAE by 2.27%
  and RMSE by 1.80%.

## Business Applications

- Motion picture financial analysis
- Preliminary box-office revenue forecasting
- Film production planning
- Talent performance evaluation
- Entertainment industry analytics

## Limitations

The model exhibits systematic revenue underprediction
and substantial prediction errors for some movies.

The dataset does not fully capture marketing costs,
distribution strategy, inflation or current market
conditions.

Historical revenue availability is approximated
using release dates.

The exported estimator requires the original
feature-generation workflow.

This project is a research prototype and is not
intended to guarantee financial outcomes.

## Future Development

- Power BI dashboard
- Updated movie industry datasets
- Domestic and international revenue forecasting
- Prediction uncertainty estimation
- Complete inference pipeline


## Movie Revenue Prediction Engine

The prediction engine uses a trained Gradient Boosting Regressor to estimate box-office revenue for proposed films.

### Key Capabilities

- Revenue forecasting using 33 model features
- Production budget sensitivity analysis
- Genre sensitivity analysis
- Estimated profitability and ROI
- Break-even box-office calculations
- Conservative, base-case, and optimistic scenarios
- Standalone model verification

### Model Performance

| Metric | Result |
|---|---:|
| Training Movies | 2,056 |
| Validation Movies | 515 |
| Model Features | 33 |
| R² (Log Scale) | 0.5336 |
| R² (Dollar Scale) | 0.4677 |
| MAE (Log Scale) | 0.9268 |
| RMSE (Log Scale) | 1.2880 |

### Case Study: Blind Eyes

An independent crime thriller was used to demonstrate the prediction engine.

| Financial Metric | Estimate |
|---|---:|
| Production Budget | $3.50M |
| Marketing Budget | $1.50M |
| Predicted Box Office | $19.14M |
| Estimated Profit | $4.57M |
| Estimated ROI | 91.38% |
| Break-even Box Office | $10.00M |

Financial estimates assume 50% box-office revenue retention and exclude additional fees and revenue sources.

Predictions are exploratory estimates, not guaranteed financial outcomes. Historical prediction errors remain substantial, and scenario ranges are illustrative rather than statistical confidence intervals.

### Prediction Notebook

[Open Movie Revenue Predictor](Movie_Revenue_Predictor.ipynb)

### Future Development

- Interactive Streamlit application
- User-friendly movie input interface
- Automated financial scenario analysis
- Cloud deployment
- Improved independent film forecasting


## Author

Jerry Jerome

Computer Engineering | Data Science |
Machine Learning | Entertainment Analytics
