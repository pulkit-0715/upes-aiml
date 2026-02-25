#----------Lab 5----------
#--------exploratory data analysis of dataset imported in the lab 4.

import pandas as pd
import numpy as np
nba = pd.read_csv("/Users/pulkitsingh/Documents/B.Tech/AIML/dataset/nba_all_elo.csv")

#Querying Your Dataset
current_decade = nba[nba["year_id"] > 2010]
print(current_decade.shape)

games_with_notes = nba[nba["notes"].notnull()]     
print (games_with_notes.shape)

ers = nba[nba["fran_id"].str.endswith("ers")]
print (ers.shape)

print (nba.groupby("fran_id", sort=False)["pts"].sum())

# find Missing Values
rows_without_missing_data = nba.dropna()
print (rows_without_missing_data.shape)

data_without_missing_columns = nba.dropna(axis=1)
print (data_without_missing_columns.shape)

data_with_default_notes = nba.copy()
data_with_default_notes["notes"].fillna(value="no notes at all", 
                                        inplace=True )
print (data_with_default_notes["notes"].describe())

# Invalid Values
print (nba[nba["pts"] == 0])

# Inconsistent Values
print (nba[(nba["pts"] > nba["opp_pts"]) & (nba["game_result"] != 'W')].empty)
print (nba[(nba["pts"] < nba["opp_pts"]) & (nba["game_result"] != 'L')].empty)

#Visualizing Your pandas DataFrame
print(nba[nba["fran_id"] == "Knicks"].groupby("year_id")["pts"].sum().plot())

# Combining Multiple Datasets
city_employee_count = pd.Series({"Amsterdam": 5, "Tokyo": 8})
city_revenues = pd.Series([4200, 8000, 6500], index=["Amsterdam", "Toronto", "Tokyo"])
city_data = pd.DataFrame({ "revenue": city_revenues,"employee_count": city_employee_count})
further_city_data = pd.DataFrame( {"revenue": [7000, 3400], "employee_count":[2, 2]}, 
                                 index=["New York", "Barcelona"])
all_city_data = pd.concat([city_data, further_city_data], sort=False)
print (all_city_data)

#print (nba.describe())
#print (nba.info())
print (nba["team_id"].value_counts())
#print (nba["fran_id"].value_counts())
#print (nba.loc[nba["fran_id"] == "Lakers", "team_id"].value_counts())
#print (pd.set_option("display.max.columns", None))
#print (pd.set_option("display.precision", 2))
#print (type(nba))
#print (len(nba))