#pandas is a python library built specifically for working with tabular data, instead of writing loops, we can write queries
import pandas as pd
import numpy as np
'''
Pandas has 2 fundamental data strucutures
1. Series: data present in individual columns, automatically gets an index
2. DataFrame: Collection of all Series that share the same index (Row), dictionary of lists

In a dataframe all series should be of the same size
'''
ages = pd.Series([10,11,12])
#custom indices
ages = pd.Series([10,11,12],
                index = ["Alice" , "Bob" , "Charlie"])
ages["Alice"] # to access element from a Series
df = pd.DataFrame({
    "Name":["Alice","Bob","Charlie"],
    "Age":[11,19,20],
    "Grade":[8,9,9]
})
df["Name"] # returns the series
df.shape # property of the df, returns a tuple (row, column)
df.columns # returns the key of the series
df.dtypes # returns the data type each Series holds
df.head() # returns the first few rows, default = 5
df.tail() # returns the last five rows
df.head(3) #returns a particular number of rows
# df.info() # gives entire info about the dataframe
#selection
df["Name"] # returns 1 series
df[["Name","Age"]] # to select multiple series

'''
.loc[row_label,col_label]-> select data from dataframe using row/column labels
'''
df.loc[1] # row with label 1
df.loc[[0,1]] #to select multiple rows
df.loc[1,"Grade"] # returns the value present at 1st row having key as Grade, similar to how we access element in numpy matrix
df.loc[:,["Age","Name"]] #selecting multiple series from all rows
df.loc[:,:] #entire data frame

'''
.iloc[]->position based indexing
stands for ignore labels use integer locations
.iloc[] follows standard python rules
'''
df.iloc[1,2] # equivalent to df.loc[1,"Grade"]
df.iloc[0:2] # returns the first 2 rows

#filtering
df[df["Age"]>10] # returns the data frames having age > 10
df[df["Name"].isin(["Alice","Dave"])] #isin()-> vectorized memborship operator
df[df["Age"].between(10,20)]

#filtering in .loc[]
df.loc[df["Grade"] > 7, ["Name", "Grade"]]

#.query()
df.query("Age>10 and Grade > 7")

'''
csv-> comma seperated values
each line => one row
commas=>column seperators

'''
df = pd.read_csv("sample.csv")
# if file has no headers i.e. Name, Age, Grade => then df = pd.read_csv("sample.csv",header=None)

#if seperator is different
# df = pd.read_csv("sample.csv",sep=";")

#custom column names
df = pd.read_csv("sample.csv", names=["Name", "Age", "Marks"])

# to choose only particular columns
df = pd.read_csv("sample.csv", usecols=["Name", "Marks"])

#to handle missing values
df = pd.read_csv("sample.csv", na_values=["NA", "?", ""])

# to save a csv file
df.to_csv("output.csv", index=False)


'''
excel files
-> requires openpyxl installed to open the excel file 
'''
df = pd.read_excel("sample.xlsx")
# print(df)

#to save a df to an excel
df.to_excel("output.xlsx", index=False)

'''
pandas practice on real data set->titanic dataset
'''
df = pd.read_csv("titanic.csv")
df[["Name","Sex","Age","Fare"]].head()
# sorting-> sort_values() returns a copy
#if we want to modify original list, add a parameter, inplace = True
#single
df.sort_values("Fare",ascending=False)
#sort by multiple values
df.sort_values(["Fare","Age"], ascending=[False,False]).head()


#handling missing values
#in pandas missing values are treated as NaN
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [20, np.nan, 22, 25],
    "Salary": [50000, 60000, np.nan, 70000]
})

# print(df.isna()) -> returns equivalent boolean matrix
# print(df.isna().sum()) -> returns series wise number of missing values
# print(df.dropna()) -> returns dataframe not containing rows having na in them
# print(df.dropna(axis = 1)) -> drops columns containing missing values
# print(df.fillna(0)) -> fills the na values with 0

# to replace na values of a single column
df["Age"] = df["Age"].fillna(21)

# replace na with column mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

df.ffill() # forward fill, it fills the nan value with the previous valid value
df.bfill() # backward fill, it fills the nan value with the next valid value



#GROUP BY
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Department": ["IT", "HR", "IT", "HR", "IT"],
    "Salary": [100, 80, 120, 90, 110]
})

df.groupby("Department")["Salary"].mean() # returns the mean of the salarys after grouping them by their departments

#multiple aggregations
df.groupby("Department")["Salary"].agg(["mean", "min", "max"])

#grouping by multiple columns
df.groupby(["Department", "Gender"])["Salary"].mean()

#by default groups are sorted alphabetically, to undo that
df.groupby("Department", sort = "False")

#transform() applies a function within each group and returns a Series (or DataFrame) with the same shape as the original
#transform() -> create a new column using group information
df["DeptAvg"] = (
    df.groupby("Department")["Salary"]
      .transform("mean")
)

#filter() -> remove groups that don't meet a certain condition 
df = pd.DataFrame({
    "Team": ["A", "A", "B", "C"],
    "Score": [10, 20, 30, 40]
})

df.groupby("Team").filter(lambda g: len(g) >= 2) # returns players having more than 2 players

df.groupby("Department").filter(
    lambda g: g["Salary"].mean() >= 100
) # keep departments having average salary greater than equal to 100


#Merge and Joins
students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"]
})

marks = pd.DataFrame({
    "ID": [1, 2, 3],
    "Marks": [85, 72, 91]
})

#basic merge
df = pd.merge(students, marks, on="ID")

#inner join is default
df = pd.merge(students, marks, on="ID", how = "inner")

#left join
pd.merge(students, marks, on="ID", how="left")

# right join
pd.merge(students, marks, on="ID", how="right")

# outter join
pd.merge(students, marks, on="ID", how="outer")

#sometimes the pk can have different names in the df so we have to merge as follows
pd.merge(
    students,
    marks,
    left_on="StudentID",
    right_on="ID"
)

# merging on multiple keys
# pd.merge(
#     df1,
#     df2,
#     on=["ID", "Year"]
# )

# Basic Data Analysis or EDA-> exploratory data analaysis
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Age": [20, 21, 19, 25, 22],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 60000, 55000, 70000, 62000]
})

df.head() # to look at the first 5 rows
df.shape # to understand the structure
df.columns # to understand the labels of the series
df.info() #gives knowledge about the df
df.describe() # ouputs numerical values only, gives all statistical measures values
df["Department"].unique() # returns only the unique rows
df["Department"].nunique() # returns the count of the unique rows
df["Department"].value_counts() # returns department and the number of time they appear, similar to Counter present in itertools
df.sort_values("Age") #by default ascending

