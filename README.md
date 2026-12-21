# Manufacturing Data Engineering Pipeline

## Project Overview

An end-to-end data engineering project that simulates manufacturing production and quality testing environments.

The project demonstrates data ingestion, data cleaning, transformation, relational database design, SQL analytics, and manufacturing performance visualization.

## Business Objectives

- Monitor manufacturing yield and production volume.
- Identify machines and products with high failure rates.
- Track production performance across shifts.
- Detect missing measurements and duplicate records.
- Analyze first-pass yield and retest performance.
- Automate manufacturing performance reporting.

## Technology Stack

- Python
- Pandas
- NumPy
- PostgreSQL
- SQL
- Tableau or Streamlit
- Git and GitHub

## Dataset

The project uses entirely synthetic manufacturing data.

Four relational tables will be generated:

- production_tests
- products
- machines
- operators

The dataset will contain approximately 100,000 production test records, including simulated missing values, duplicate records, failed tests, and retests.

No proprietary company data is used.

## Project Roadmap

- [ ] Design dataset and database schema
- [ ] Generate synthetic data using Python
- [ ] Build data ingestion pipeline
- [ ] Implement data quality checks
- [ ] Load cleaned data into PostgreSQL
- [ ] Develop SQL transformations
- [ ] Build manufacturing KPI dashboard
- [ ] Automate pipeline execution
- [ ] Document results and findings

## Project Status

In development.
