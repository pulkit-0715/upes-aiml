#lab1
#import dasatset and check the downloaded dataset

import requests

download_url="https://raw.githubusercontent.com/fivethirtyeight/data/master/nba-elo/nbaallelo.csv"
target="nba_all_elo.csv"
response=requests.get(download_url)#get means to fetch data
response.raise_for_status()#check that request was successful
with open(target,"wb")as f:
    f.write(response.content)
print(f"Download ready.")