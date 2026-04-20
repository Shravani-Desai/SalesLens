# SalesLens — E-Commerce Sales Analysis

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)

## Overview
Analysis of 3 years of retail sales data (150,000 transactions) across 6 regions 
and 8 product categories, uncovering seasonal trends, top-selling categories, 
and regional revenue patterns.

## Key Findings
- **Nov–Dec** consistently generate the highest revenue every year (festive season spike)
- **Electronics** accounts for 53% of all revenue (₹1.59 crore out of ₹2.97 crore)
- **North region** leads with 21.32% of total revenue
- **February** is the weakest month across all 3 years

## Charts
| Chart | Description |
|-------|-------------|
| Time-series plot | Monthly revenue trend across 2022–2024 |
| Category bar chart | Revenue breakdown by product category |
| Heatmap | Category vs month revenue patterns |
| Regional bar chart | Revenue contribution by region |

## Tech Stack
- **Python 3** — core language
- **Pandas** — data loading, cleaning, merging and analysis
- **Matplotlib & Seaborn** — data visualisation
- **Jupyter Notebook** — interactive report
- **NumPy & Faker** — synthetic data generation

## Project Structure

    SalesLens/
    ├── data/
    │   ├── raw/          → original CSV files
    │   └── processed/    → cleaned master dataset
    ├── notebooks/
    │   └── report.ipynb  → full analysis and report
    ├── visuals/          → saved chart images
    └── generate_data.py  → synthetic data generator

## How to Run
1. Clone the repository
git clone https://github.com/Shravani-Desai/SalesLens.git

2. Install dependencies
pip install pandas numpy matplotlib seaborn faker jupyter openpyxl

3. Generate the data
python generate_data.py

4. Open the notebook
jupyter notebook notebooks/report.ipynb

## Author
**Shravani Desai** — [GitHub](https://github.com/Shravani-Desai)