import pandas as pd
import numpy as np

string_list = ["String1", "String2", "String3", "String4", "String5"]
s1 = pd.Series(string_list)

random_array = np.random.randint(0, 101, 5)
s2 = pd.Series(random_array)

random_values = np.random.randint(0, 101, 5)
data_dict = dict(zip(string_list, random_values))
s3 = pd.Series(data_dict)

"""following lines are written in this way to pack it in 3 lines
"""

df = pd.DataFrame({"String_Data": s1,"Random_Integers": s2,
    "Dictionary_Data": s3.reset_index(drop=True)})

print(df)
