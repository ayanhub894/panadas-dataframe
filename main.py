import pandas as pd 
import numpy as np 
exam_results = {
    'names':['Ayan','Boby','Cathy','Daisy','Ethan'], 
    'scores':[85, np.nan, 78, 90, 88], 
    'attempts':[1, 2, 1, 3, 2], 
    'qualify':['yes', 'no', 'yes', 'yes', 'no'],
} 
labels = ['a', 'b', 'c', 'd', 'e'] 
dataframe = pd.DataFrame(exam_results, index=labels) 
print("Results:\n", dataframe) 
print("Information about the DataFrame:", dataframe.info())
