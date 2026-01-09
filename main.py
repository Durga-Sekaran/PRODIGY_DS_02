import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df_test = pd.read_csv(r"titanic\test.csv")
print("preview of the test\n",df_test.head())
print("info of test\n",df_test.info())
print("description of test\n",df_test.describe())
print("null values of test\n",df_test.isnull().sum())
print("shape of test\n",df_test.shape)
print("columns of test\n",df_test.columns)


df_train = pd.read_csv(r"titanic\train.csv")
print("preview of the train\n",df_train.head())
print("info of train\n",df_train.info())
print("description of train\n",df_train.describe())
print("null values of train\n",df_train.isnull().sum())
print("shape of train\n",df_train.shape)
print("columns of train\n",df_train.columns)

#-----train data cleaning-----
df_train['Age'].fillna(df_train['Age'].median(),inplace=True)
df_train['Embarked'].fillna(df_train['Embarked'].mode()[0],inplace=True)
df_train.drop(columns=['Cabin'],inplace=True)
df_train.drop(columns=['PassengerId','Name','Ticket'],inplace=True)
print(df_train.isnull().sum())

#-----test data cleaning-----
df_test['Age'].fillna(df_train['Age'].median(),inplace=True)
df_test['Fare'].fillna(df_train['Fare'].median(),inplace=True)
df_test.drop(columns=['Cabin'],inplace=True)
df_test.drop(columns=['PassengerId','Name','Ticket'],inplace=True)
print(df_test.isnull().sum())


#-----visualization---------

fig,axes=plt.subplots(2,3,figsize=(18,10))
sns.set_style("whitegrid")

#-------susvival distribution--------
sns.countplot(x='Survived',data=df_train,ax=axes[0,0],palette=['red','blue'])
axes[0,0].set_title("Survival Distribution")

#-------passenger class distribution-------
sns.countplot(x='Pclass',data=df_train,ax=axes[0,1],palette=['red','blue','green'])
axes[0,1].set_title("Passenger Class DIstribution")

#-------gender distribution-------
sns.countplot(x='Sex',data=df_train,ax=axes[0,2],palette=['blue','violet'])
axes[0,2].set_title("Gender Distribution")

#-------Age distribution-------
sns.histplot(df_train['Age'],bins=30,ax=axes[1,0],color='purple',kde=True)
axes[1,0].set_title("Age Distribution")

#-------Fare distribution--------
sns.histplot(df_train['Fare'],bins=30,ax=axes[1,1],color='blue',kde=True)
axes[1,1].set_title("Fare Distribution")

axes[1,2].axis('off')
plt.suptitle("Exploratory Data Analysis of Titanic Dataset",fontsize=16,y=0.98)
plt.tight_layout()
plt.show()

#--------survival by passenger class & gender---------
fig,axes=plt.subplots(1,2,figsize=(18,5))

#-------survival by passenger class-------
sns.countplot(x='Pclass',hue='Survived',data=df_train,ax=axes[0],palette=['red','blue'])
axes[0].set_title("Survival by Passenger Class")

#-------survival by gender---------
sns.countplot(x='Sex',hue='Survived',data=df_train,ax=axes[1],palette='Set2')
axes[1].set_title("Survival by Gender")

plt.tight_layout()
plt.show()

#-------Correlation heatmap-------
plt.figure(figsize=(6,4))
sns.heatmap(df_train[['Survived','Age','Fare','Pclass']].corr(),annot=True,cmap='coolwarm',fmt=".2f")
plt.title('Correlation Heatmap')
plt.show()
