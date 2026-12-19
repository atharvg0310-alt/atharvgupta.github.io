# import pandas as pd
# df=pd.read_csv("C:\\Users\\Diya\\OneDrive\\Desktop\\S2-OfficeSupplies.csv")
# print(df.to_string(index=False))

# import pandas as pd

# data = {
#     "Name": ["Aditya", "Agrim", "Atharv"],
#     "Age": [21, 18, 19],
#     "City": ["Agra", "Kanpur", "Orai"]
# }

# df = pd.DataFrame(data)
# print(df)
# df.to_csv("yibnk.csv")

# import pandas as pd
# df=pd.read_csv("C:\\Users\\Diya\\OneDrive\\Desktop\\S2-OfficeSupplies.csv")
# print(df)

# import pandas as pd

# data = {
#     "Name": ["Aditya", "Agrim", "Atharv"],
#     "Age": [21, 18, 19],
#     "City": ["Agra", "Kanpur", "Orai"]
# }

# df = pd.DataFrame(data)
# print(df)
# df.to_excel("yibnk.xlsx")

# import pandas as pd
# df=pd.read_csv("C:\\Users\\Diya\\OneDrive\\Desktop\\S2-OfficeSupplies.csv")
# print(df.sort_values(by="Region",ascending=True))

# import pandas as pd
# df=pd.read_csv("C:\\Users\\Diya\\OneDrive\\Desktop\\S2-OfficeSupplies.csv")
# print(df.sort_index(ascending=False))

# import pandas as pd
# df=pd.read_csv("C:\\Users\\Diya\\OneDrive\\Desktop\\S2-OfficeSupplies.csv")
# print(df.nsmallest(20,"Units"))

# import pandas as pd
# df=pd.read_csv("C:\\Users\\Diya\\OneDrive\\Desktop\\S2-OfficeSupplies.csv")
# df=["Revenue"]=df["Units"]*df["Unit Price"]
# print(df["Revenue"].sum())

# import pandas as pd
# df=pd.read_excel(r"C:\Users\Diya\OneDrive\Documents\Employee Dataset.xlsx")
# result=df.groupby("Gender")["Emp Name"].count()
# print(result)

# import pandas as pd
# df=pd.read_csv(r"C:\Users\Diya\OneDrive\Desktop\Employee Dataset.csv")
# result=df.groupby("Gender")["Emp Name"].count()
# print(result)

# import pandas as pd
# df=pd.read_csv(r"C:\Users\Diya\OneDrive\Desktop\Employee Dataset.csv")
# result=df[df["Department"]=='IT']
# print(result)

# import pandas as pd
# df=pd.read_csv(r"C:\Users\Diya\OneDrive\Desktop\Employee Dataset.csv")
# result=df[df["Department"]=='Sales' & (df["Marital Status"]=='Married') & (df["Gender"]=='Male')]
# print(result.to_string(index=False))

# import pandas as pd
# df=pd.read_csv(r"C:\Users\Diya\OneDrive\Desktop\Employee Dataset.csv")
# result=df[("Department"=='Marketing') | (df["Salary"]>=45000)]
# print(result)

# import pandas as pd
# df=pd.read_csv(r"C:\Users\Diya\OneDrive\Desktop\Employee Dataset.csv")
# result=df["Salary"]
# print(result.nlargest(10))

import pandas as pd
df=pd.read_excel(r"C:\Users\Diya\OneDrive\Desktop\Employee Dataset.xlsx")
df["State"] = df["State"].replace("Uttar Pradesh","Madhya Pradesh")
print(df.to_string(index=False))