# import pandas as pd
# cust=pd.read_excel(r"C:\Users\Diya\OneDrive\Desktop\Merge Query Data.xlsx", sheet_name="Customer Details")
# ord=pd.read_excel(r"C:\Users\Diya\OneDrive\Desktop\Merge Query Data.xlsx", sheet_name="Order Details")

import pandas as pd
products=pd.DataFrame({"Product": ["Shirt", "T-Shirt"]})
sizes=pd.DataFrame({"Size": ["S","M","L"]})
result=pd.merge(products,sizes,how="cross")
print(result)