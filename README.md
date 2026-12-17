# Retail Sales Performance & Profitability Analysis using Python

## Project Overview
This project analyzes retail transaction data using Python (`pandas` and `matplotlib`) to uncover revenue drivers, regional sales trends, and the impact of discounting on net profit margins.

## Dataset Used
- **Dataset Name:** Retail Sales Performance Dataset (`retail_sales_dataset.csv`)
- **Records:** 150 retail transactions across 5 product categories and 4 regions.
- **Features:** `Order_ID`, `Order_Date`, `Region`, `Category`, `Quantity`, `Unit_Price`, `Discount_Pct`, `Sales`, `Profit`.

## Tools & Libraries
- Python 3
- Pandas (Data cleaning, grouping, and aggregation)
- Matplotlib (Data visualization)

## Key Findings
1. **Top Revenue Driver:** Electronics generates the highest overall sales volume and net profit due to higher unit prices.
2. **Discount Impact:** Higher discount tiers (25%–30%) noticeably compress profit margins even when order quantities increase.
3. **Regional Distribution:** Sales are distributed across North, South, East, and West regions, allowing targeted inventory allocation.

## Repository Structure
- `retail_sales_analysis.py` – Main Python script for exploratory data analysis and charting.
- `retail_sales_dataset.csv` – Structured retail sales dataset.
- `IBM_Python_Project_Presentation.pdf` – Project presentation slides summarizing methodology and results.
- `README.md` – Project documentation.

## How to Run
```bash
pip install pandas matplotlib
python retail_sales_analysis.py
```
