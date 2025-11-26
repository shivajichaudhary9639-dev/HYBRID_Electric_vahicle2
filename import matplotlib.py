import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# # Sample Data
# data = {
#     'x': [5, 7, 8, 7, 6, 9, 5, 4, 7, 8],
#     'y': [99, 86, 87, 88, 100, 86, 103, 87, 94, 78]
# }
# df = pd.DataFrame(data)

# # Matplotlib Scatter Plot
# plt.figure(figsize=(6, 4))
# plt.scatter(df['x'], df['y'], color='blue', marker='o')
# plt.title('Scatter Plot (Matplotlib)')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# # Seaborn Scatter Plot
# sns.scatterplot(data=df, x='x', y='y')
# plt.title('Scatter Plot (Seaborn)')
# plt.show()
# KDE (Density) Plot for X
# sns.kdeplot(data=df['x'], fill=True)
# plt.title('Density Plot for X (Seaborn)')
# plt.show()

# # KDE (Density) Plot for Y
# sns.kdeplot(data=df['y'], fill=True, color='green')
# plt.title('Density Plot for Y (Seaborn)')
# plt.show()
# y=data['MEDV']
# x=data.drop('MEDV',axis=1,inplace=true)
# x=data
# from sklearn.model_selection import train_test_split
# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
# plt.tittle('x_train,x_test,y_train,y_test')
# plt.show()
#x_train.shape
rm_train ="x_train"['rm']
rm_test ="x_test"['rm']
from sklearn.linear_model import LinearRegression
model =LinearRegression()
model.fit(rm_train,y)
model.fit(rm_train.values.reshape(-1,1),y_train)


