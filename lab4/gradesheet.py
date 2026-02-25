# Making Data Set

import numpy as np
import pandas as pd
data = {
    'Subject': ['Maths','programming in C','EVS','Physics','managing self','Linux'],
    'Marks': [79,85,85,60,90,90],
    'Grade': ['A+','O','O','B+','O','O'],
    #'Image': ['upes.png'] * 6
}

df = pd.DataFrame(data)
print(df)
