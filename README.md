# Supplier Delivery Risk Intelligence

## Project Overview
Supplier Delivery Risk Intelligence is a data analytics project that analyzes supplier delivery performance and identifies factors associated with longer delivery lead times.

The project uses Python, MySQL, and Power BI to inspect, analyze, and visualize supply chain delivery data.

## Business Problem
Long delivery lead times can make supply chain planning difficult. Businesses need to understand how delivery distance, transport mode, season, warehouse load, and supplier performance relate to delivery time.

This project explores these factors to help identify areas that may need further investigation.

## Project Objectives
- Analyze overall delivery performance.
- Calculate average delivery lead time.
- Compare delivery times across transport modes.
- Study the relationship between distance and lead time.
- Analyze seasonal and warehouse-load patterns.
- Identify suppliers that may need further investigation.
- Present findings through an interactive Power BI dashboard.

## Tools and Technologies
- Python – Data inspection and analysis
- Pandas – Data manipulation and analysis
- MySQL – SQL-based data exploration
- Power BI – Dashboard creation and visualization
- VS Code – Development environment

## Dataset Information
- Total records: 50,000
- Total suppliers: 50
- Number of columns: 9

### Dataset Columns
- order_id
- supplier_id
- distance_km
- transport_mode
- order_quantity
- warehouse_load
- season
- delay_history
- lead_time_days

**Dataset Source:** Mendeley Data  
**DOI:** https://doi.org/10.17632/2v8cjchm65.1

The dataset is described as generated/synthetic data and is used for analytical and educational purposes.

## Key Findings

- Average delivery lead time: **33.42 days**
- Median delivery lead time: **26 days**
- Total orders with lead time greater than 60 days: **6,225**
- Average delivery lead time was highest for the Air transport category in this dataset.
- Longer distance categories showed higher average lead times.
- Monsoon orders had a higher average lead time than Normal and Peak season orders.
- Higher warehouse-load categories showed slightly higher average lead times.

These findings describe patterns in the dataset and do not establish cause-and-effect relationships.

## Project Structure

```text
Supplier_Delivery_Risk_Intelligence/
│
├── Dataset/
│   └── Supply Chain Dataset/
│       └── supply_chain_data_large.csv
│
├── Python_Code/
│   ├── inspection.py
│   └── analysis.py
│
├── SQL/
│   └── 01_data_exploration.sql
│
├── PowerBI_Dashboard/
│   ├── Supplier_Delivery_Risk_Intelligence.pbix
│   ├── Dashboard_Page1_Overview.png
│   ├── Dashboard_Page2_Delivery_Analysis.png
│   └── Dashboard_Page3_Supplier_Performance.png
│
├── Reports/
│
└── README.md
```

## Limitations
- The dataset does not contain actual promised delivery dates.
- The analysis cannot confirm whether an order was officially late.
- Transportation costs and destination details are not available.
- The analysis identifies patterns and potential risk areas, not proven causes.
- The dataset is generated/synthetic, so findings should not be treated as actual company performance.

## Future Improvements
- Add delivery cost analysis when suitable data becomes available.
- Include actual promised and delivered dates.
- Develop predictive models for estimating delivery lead time.
- Build more detailed supplier risk analysis.

## Conclusion
This project demonstrates how Python, SQL, and Power BI can be combined to analyze supply chain delivery data, identify potential delivery risk patterns, and communicate findings through dashboards.
