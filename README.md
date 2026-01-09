# 🚢 Titanic Exploratory Data Analysis (EDA)

## 📌 Project Overview
This project performs *Exploratory Data Analysis (EDA)* on the famous *Titanic dataset* to understand passenger characteristics and survival patterns.  
The analysis includes data loading, data cleaning, visualization, and correlation analysis using Python libraries.

---

## 📂 Dataset Description
The project uses two datasets:

- *train.csv* – Contains passenger details along with survival information  
- *test.csv* – Contains passenger details without survival labels  

These datasets are commonly used for learning data analysis and machine learning concepts.

---

## 🛠 Technologies & Libraries Used
- *Python*
- *Pandas* – Data manipulation and analysis
- *Matplotlib* – Data visualization
- *Seaborn* – Statistical data visualization

---

## 🧹 Data Cleaning Steps
The following preprocessing steps were applied:

### 🔹 Training Data (train.csv)
- Filled missing *Age* values using the median
- Filled missing *Embarked* values using the mode
- Dropped columns: Cabin, PassengerId, Name, Ticket

### 🔹 Test Data (test.csv)
- Filled missing *Age* values using the training dataset median
- Filled missing *Fare* values using the training dataset median
- Dropped columns: Cabin, PassengerId, Name, Ticket

After cleaning, both datasets contain *no missing values* in the used columns.

---

## 📊 Exploratory Data Analysis (EDA)
The following visualizations were created:

1. *Survival Distribution*  
   Shows the number of passengers who survived vs did not survive.

2. *Passenger Class Distribution*  
   Displays the count of passengers in each class (1st, 2nd, 3rd).

3. *Gender Distribution*  
   Shows the number of male and female passengers.

4. *Age Distribution*  
   Histogram with KDE to visualize passenger age spread.

5. *Fare Distribution*  
   Histogram with KDE to analyze ticket fare distribution.

6. *Survival by Passenger Class*  
   Compares survival counts across passenger classes.

7. *Survival by Gender*  
   Compares survival rates between males and females.

8. *Correlation Heatmap*  
   Displays correlation between numerical features:
   - Survived
   - Age
   - Fare
   - Pclass

---

## 🔍 Key Insights
- Females had a *higher survival rate* compared to males
- Passengers in *1st class* survived more than those in lower classes
- *Fare* shows a positive correlation with survival
- *Pclass* shows a negative correlation with survival

---

## ▶ How to Run the Project
1. Ensure Python is installed  
2. Install required libraries:
   ```bash
   pip install pandas matplotlib seaborn