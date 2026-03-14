import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    # 'type': ['house','house','house','house','house','apartment','apartment','apartment','apartment','apartment'],
    'type': [1,1,1,1,1,0,0,0,0,0],  # 1 for house, 0 for apartment
    'Area': [1200,1500,1800,2200,2500,1200,1500,1800,2200,2500],
    'Bedrooms': [2,3,3,4,4,2,3,3,4,4],
    'Bathrooms': [1,2,2,3,3,1,2,2,3,3],
    'Age': [5,3,10,2,1,5,3,10,2,1],
    'Price': [300000,400000,450000,600000,650000,100000 ,200000,300000,400000,500000]
}

df = pd.DataFrame(data)

# Features and target
X = df[['type','Area','Bedrooms','Bathrooms','Age']]
y = df['Price']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

# Model
model = LinearRegression()
model.fit(X_train,y_train)

# Prediction
a=1
while a==1:
    type_of_house = int(input("Enter the type of house (1 for house, 0 for apartment): "))
    Area=int(input("Enter the area of the house: "))
    Bedrooms=int(input("Enter the number of bedrooms: "))   
    Bathrooms=int(input("Enter the number of bathrooms: "))
    Age=int(input("Enter the age of the house: "))
    # a=int(input("Do you want to predict another house price? (1 for yes, 0 for no): "))
    prediction = model.predict([[type_of_house, Area, Bedrooms, Bathrooms, Age]])

    print("Predicted House Price:", prediction)
    a=int(input("Do you want to predict another house price? (1 for yes, 0 for no): "))

print("Thank you for using the house price prediction model!")

# git remote add origin https://github.com/mpsinghmandawariya/machine_learning.git
# git branch -M main
# git push -u origin main