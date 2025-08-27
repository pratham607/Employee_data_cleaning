import pandas as pd
df=pd.read_csv("messy_employee_dataset.csv")
#print(df)
#print(df["Employee_ID"])
df.loc[8,"Employee_ID"]="E107"
df.sort_values(by="Employee_ID",ascending=True,inplace=True)
df.loc[2,"Name"]="Ranvijay"
df["Age"]=df["Age"].replace("Twenty Five",25)
df["Age"]=pd.to_numeric(df["Age"],errors="coerce")
df["Age"]=df["Age"].interpolate(method="linear")
df.loc[4,"Department"]="IT"
df["Salary"]=df["Salary"].replace("Sixty Thousand",60000)
df["Salary"]=pd.to_numeric(df["Salary"],errors="coerce")
df["Salary"]=df["Salary"].interpolate(method="linear")
df.loc[6,"Joining_Date"]="2018-08-2"
df["Joining_Date"]=df["Joining_Date"].replace("Not Available","2017-09-4")
df.loc[3,"Location"]="Mumbai"
df.loc[8,"Location"]="Mumbai"
df.loc[7,"Name"]="Swarali"
df['Joining_Date']=df['Joining_Date'].replace("2020/15/40","2020-15-4")
df.to_csv("cleaned_data.csv",index=False)
print(df)
