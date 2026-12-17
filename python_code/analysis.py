import pandas as pd
from pathlib import Path

#load dataset
project_folder=Path(__file__).resolve().parent.parent
file_path=project_folder / "Dataset" / "Supply Chain Dataset" / "Supply Chain Dataset" /"supply_chain_data_large.csv"
df=pd.read_csv(file_path)

#basic lead  time analysis
print("LEAD TIME ANALYSIS")
print("-------------------")


print("Average lead time:",df['lead_time_days'].mean())
print("Median lead time:",df['lead_time_days'].median())
print("Minimum lead time: ",df['lead_time_days'].min())
print("maxximum lead time:",df["lead_time_days"].max())


#Find orders taking more than 60 days

long_orders=df[df["lead_time_days"]>60]

print("\n ORDERS TAKING MORE THAN 60 DAYS")
print("NUMBERS OF ORDERS:",len(long_orders))

print("\n Sample of long -duration orders:")
print(long_orders.head(10))


#to find the average distance
print(df["distance_km"].mean())


#grouping orders by distance(to find relation between the distance and delivery whether the distance is effecting order delivery or not)
df["distance_category"]=pd.cut(
    df["distance_km"],
    bins=[0,500,1000,1500,2000],
    labels=["Short","Medium","Long","very LOng"]
    
)

print("\n AVERAGE LEAD BY DISTANCE")
print(df.groupby("distance_category",observed=True)["lead_time_days"].mean())

#to find which transportation is better(ship,train,air,truck)
print("\n AVERAGE LEAD BY TRANSPORT MODE") 
print(df.groupby("transport_mode")["lead_time_days"].mean())

#we found that air transporation is better so let's find whether it handle long distance or not
print("\\n AVERAGE DISTANCE BYTRANSPORT MODE")
print(df.groupby("transport_mode")["distance_km"].mean())

#in above we found all transporatation travelling average is same so find out reason we will be going with workload and season analysis
print("\n AVERAGE LEAD TIME BY SEASON")
print(df.groupby("season")["lead_time_days"].mean())

#now check the relationship between warehouse load and delivery lead time.
print("\nAVERAGE LEAD TIME BY WAREHOUSE LOAD")
print("-------------------------------------")
df["load_category"]=pd.cut(
    df["warehouse_load"],
    bins=[0,0.33,0.66,1.0],
    labels=["Low","Medium","High"],
    include_lowest=True
)
load_analysis=df.groupby("load_category",observed=True)["lead_time_days"].mean()
print(load_analysis)
#Does transport mode affect lead time differently depending on the distance travelled?
print("\nLEAD TIME BY DISTANCE AND TRANSPORT MODE")
print("-----------------------------------------")
distance_transport=df.groupby(
    ["distance_category","transport_mode"],
    observed=True
)["lead_time_days"].mean().unstack()
print(distance_transport)
#Our previous table analysed all orders. Now let's analyse only orders in the Low warehouse-load category.
print("\nLOW WAREHOUSE LOAD:DISTANCE AND TRANSPORT ANALYSIS")
print("---------------------------------------------")
low_load_orders=df[df['load_category']=="Low"]
low_load_analysis = low_load_orders.groupby(
    ["distance_category","transport_mode"],
    observed=True
)["lead_time_days"].mean().unstack()
print(low_load_analysis)
#Step 1: Analyse supplier performance

print("\nSUPPLIER RELIABILITY ANALYSIS")
print("-----------------------------")

supplier_analysis = df.groupby("supplier_id").agg(
    total_orders=("order_id", "count"),
    avg_lead_time=("lead_time_days", "mean"),
    avg_delay_history=("delay_history", "mean")
)

print("\nTOP 10 SUPPLIERS WITH HIGHEST AVERAGE LEAD TIME")
print(supplier_analysis.sort_values(
    by="avg_lead_time", ascending=False
).head(10))

print("\nTOP 10 SUPPLIERS WITH HIGHEST DELAY HISTORY")
print(supplier_analysis.sort_values(
    by="avg_delay_history", ascending=False
).head(10))

#Find suppliers that need attention
print("\nSUPPLIERS REQUIRING FURTHER INVESTIGATION")
print("----------------------------")
overall_lead=df["lead_time_days"].mean()
overall_delay=df["delay_history"].mean()
risk_suppliers=supplier_analysis[
    (supplier_analysis["avg_lead_time"]>overall_lead)&
    (supplier_analysis["avg_delay_history"]>overall_delay)

]
print(risk_suppliers.sort_values(
    by="avg_lead_time",ascending=False
))