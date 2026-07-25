import pandas as pd
import numpy as np
import csv_reader as csvr
def analyzer(dataframe):
    summary={}
    summary["Rows"]=len(dataframe)
    summary["columns"]=len(dataframe.columns)
    summary["Column_names"]=list(dataframe.columns)
    summary["datatypes"]=dataframe.dtypes
    summary["Miising Values"]=dataframe.isnull().sum()
    numerical_columns=dataframe.select_dtypes(include="number").columns
    numeric_summary={}
    for i in numerical_columns:
        numeric_summary[i] = {
        "min": dataframe[i].min(),
        "max": dataframe[i].max(),
        "mean": dataframe[i].mean()
    }
    summary["Numerical Summary"]=numeric_summary
    category=dataframe.select_dtypes(include="object").columns
    categorical_summary={}
    for i in category:
        categorical_summary[i]=dataframe[i].value_counts().to_dict()
    summary["categorical summary"]=categorical_summary
    summary["Sample data"]=dataframe.head().to_dict()
    return [dataframe,summary]
