# Import libraries
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt


data={
    
    "hours":[1,2,3,4,5,6,7,8,9,10],
    
    "marks":[40,50,60,70,75,80,85,90,95,100]

}

df=pd.DataFrame(data)

df.plot(x='hours',y='marks')
plt.show()

X=df[["hours"]]
y=df["marks"]

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2)

model=LinearRegression()

model.fit(X_train,y_train);

hour=int(input("Enter hour:"))
hour=pd.DataFrame([[hour]], columns=["hours"])

marks=model.predict(hour)

print(marks)
