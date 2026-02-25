# Making Data Set

import numpy as np
import pandas as pd


data = {  'Name': ['Naman','Bhuvan','Raj','Maman','Kabir','Arpit','Pulkit', 'Balooni','Chirag','Sidu'],
          'Marks' : [84,89,79,88,84,74,67,90,94,56],
          'Grade': [ 'A+','O','A+','A','A','A','B','O','O','C'] }
df=pd.DataFrame(data)
print(df.head(10))
print(df.info())
print(df.max())
print(df.isnull())
print(df.notnull())
#print(df.len())

