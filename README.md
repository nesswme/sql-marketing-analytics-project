# SQL Marketing Analytics Project

## Overview

This project analyzes a marketing dataset to evaluate campaign performance, user behavior, and revenue trends. Using SQL for data storage and Python for analysis, the project demonstrates an end to end data analytics workflow.

The goal of this project is to extract meaningful insights that can support data-driven marketing decisions.

## Tools & Technologies

* **SQL (SQLite)** – data storage and querying
* **Python (pandas, matplotlib)** – data analysis and visualization
* **VS Code** – development environment

## Project Structure

```
sql-marketing-analytics-project/
├── data/
│   └── marketing_data.csv
├── SQL/
│   ├── schema.sql
│   ├── qa_checks.sql
│   └── kpi_queries.sql
├── docs/
│   ├── analysis.md
│   ├── data_summary.txt
│   └── charts/
├── analysis.py
├── project.db
└── README.md
```

## Dataset Description

The dataset contains user-level marketing data with the following fields:

* `user_id` – unique identifier for each user
* `signup_date` – date the user signed up
* `campaign` – marketing campaign source
* `purchase_amount` – amount spent by the user
* `status` – conversion status (converted / not converted)
* `timestamp` – time of purchase or interaction


## Key Insights

* Campaign performance varies significantly, with certain campaigns driving higher user acquisition and revenue.
* Campaigns with higher average purchase amounts contribute disproportionately to total revenue.
* Conversion patterns highlight differences in marketing effectiveness.
* Trends in signups and purchases reveal changes in user engagement over time.


## Visualizations

The project generates multiple charts using Python, including:

* Users by Campaign
* Status Distribution
* Purchase Amount Distribution
* Average Purchase Amount by Campaign
* Total Revenue by Campaign
* Signups Over Time
* Purchase Revenue Over Time

All visualizations can be found in:

```
docs/charts/
```

##  How to Run This Project

### 1. Clone the repository

```
git clone https://github.com/nesswme/sql-marketing-analytics-project.git
cd sql-marketing-analytics-project
```

### 2. Install dependencies

```
pip install pandas matplotlib
```

### 3. Run the analysis

```
python3 analysis.py
```

This will:

* Load the dataset
* Store data in SQLite (`project.db`)
* Generate charts in `docs/charts/`
* Create a summary and analysis report

## Key Skills Demonstrated

* Data cleaning and preprocessing
* SQL database creation and management
* Data analysis using pandas
* Data visualization using matplotlib
* Translating data into business insights
