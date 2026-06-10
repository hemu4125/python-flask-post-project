import pandas as pd

df = pd.read_csv('D:\Python\dirty_sales_data.csv')

print(df.head())
print(df.info())

# print(df.isnull().sum())
df["Age"] = df["Age"].fillna(
    df["Age"].median()
)



df["Gender"] =  df["Gender"].fillna(
    df["Gender"].mode()[0]
)

df["Customer_Name"] = df["Customer_Name"].fillna(
    "Unkonwn"
)

print(df.isnull().sum())

print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.duplicated().sum())



df["Gender"] = (df["Gender"].str.upper())
df["Gender"] = df["Gender"].replace({
    "M":"MALE",
    "F":"FEMALE",
    "UNKNOWN":"OTHER"
})

print(df["Gender"])


df.loc[(df["Age"]<18)|(df["Age"]>100),
"Age"
] = pd.NA  


df["Age"] = df["Age"].fillna(
    df["Age"].median()
)
print(df.isnull().sum())

print(df[df["Quantity"]<0])

df = df[df["Quantity"]>0]
print(df)

print(df[df["Price"]<=0])

df = df[df["Price"]>0]
print(df)




df["Sales"] = df["Quantity"]* df["Price"]

print(df)


print(df["Customer_ID"].duplicated().sum())


print(df.isnull().sum())

df.to_csv("clean_sales_data.csv",index=False)





