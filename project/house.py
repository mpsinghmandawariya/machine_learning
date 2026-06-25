import pandas as pd

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

new={
    
    "area":[100,200,300,400,500,600,700,800,900,1000],
    
    "bedrooms":[1,2,3,4,5,6,7,8,9,10],
    
    "rent":[1000,2000,3000,4000,5000,6000,7000,8000,9000,10000]
    
}

# Features
df=pd.DataFrame(new);

print(df)

# Evaluate

X=df[["area","bedrooms"]]

y=df["rent"]

Xtrain,Xtest,Ytrain,Ytest=train_test_split(X,y,test_size=0.2)

model=LinearRegression()

model.fit(Xtrain,Ytrain)

get=pd.DataFrame([[150,1]],columns=["area","bedrooms"])

value=model.predict(get)

print(value)