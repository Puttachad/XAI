import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score,classification_report, confusion_matrix
from xgboost import XGBClassifier

df = pd.read_csv("amazon.xlsx - amazon.csv")
print(df.head)

def clean_price(x):
    if pd.isna(x): return None
    return float(str(x).replace("₹","").replace(",",""))

def clean_percent(x):
    if pd.isna(x): return None
    return float(str(x).replace("%","")) 

def clean_count(x):
    if pd.isna(x): return None
    return float(str(x).replace("%",""))