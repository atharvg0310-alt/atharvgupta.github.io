# import matplotlib.pyplot as plt

# x = [3457,7687,5678,8765,1234]

# plt.plot(x)

# plt.show()



# import matplotlib.pyplot as plt

# days = [1,2,3,4,5,6,7]
# data = [1.6 , 1.1 , 1.9 , 2 , 2 , 1.7 , 0.6]

# # (1,1.6) (2,1.1)

# # '#rrggbb (0-9,a,b,c,d,e,f)
# plt.plot(days , data ,
#           color="#29bf26",
#           linewidth='2',
#           linestyle='solid',
#           marker='o',
#           markersize='20',
#           markeredgewidth='5',
#           markeredgecolor='red',
#           markerfacecolor='yellow',

#           )

# plt.xlabel("No of Days")
# plt.ylabel("Usage in GB")

# plt.show()



# import matplotlib.pyplot as plt

# # days = [1,2,3,4,5,6,7]
# days = [10,20,30,40,50,60,70]
# data = [1.6 , 1.1 , 1.9 , 2 , 2 , 1.7 , 0.6]

# # (1,1.6) (2,1.1)

# # '#rrggbb (0-9,a,b,c,d,e,f)
# plt.plot(days , data ,
#           color="#29bf26",
#           linewidth='2',
#           linestyle='solid',
#           marker='o',
#           markersize='20',
#           markeredgewidth='5',
#           markeredgecolor='red',
#           markerfacecolor='yellow',

#           )

# plt.xlabel("No of Days")
# plt.ylabel("Usage in GB")

# # plt.axis((xmin,xmax , ymin , ymax))
# plt.axis((10,70 , 0.5 , 2.5))

# # plt.xticks(days,["Mon","Tues","Wed","Thu","Fri","Sat","Sun"])
# # plt.xticks([50,55,60,65, 70, 75, 80])
# # plt.yticks(data)
# plt.grid()
# plt.gcf().set_facecolor("grey")
# plt.gca().set_facecolor("skyblue")

# plt.show()



# import matplotlib.pyplot as plt

# overs = [1,5,10,15,20,25,30,35,40,45,50]
# RCB = [5, 53 , 123 ,165,198 ,234, 268, 299, 321, 350, 374 ]
# # overs = list(range( 0 ,51 ,5))
# plt.plot(overs , RCB ,
#          marker='o' , 
#          markerfacecolor='red',
#          markersize='10'
#          )


# for x,y in zip(overs , RCB):
#   plt.text(x,y,f'({x},{y})')

# for x,y in zip(overs , RCB):
#   plt.text(x+1,y+1,f'({x},{y})',
#            fontsize=6 , 
#            color='navy',
#            ha='center',
#            rotation=35
#            )
# for i,(x,y) in enumerate(zip(overs , RCB)):
#   y_offset = 15 if i%2 == 0 else -15
#   plt.text(x,y+y_offset,f'({x},{y})',
#            fontsize=6 , 
#            color='navy')



# plt.grid(axis="both",
#          color='red',
#          linestyle='solid', 
#          linewidth=2,
#          alpha=0.5
#          )

# plt.xlabel("Overs")
# plt.ylabel("Runs")
# plt.show()

# lst = ["Apple","Mango","Banana"]

# for i in enumerate(lst,start=1):
#   print(i)



# import matplotlib.pyplot as plt

# overs = [1,5,10,15,20,25,30,35,40,45,50]
# RCB = [5, 53 , 123 ,165,198 ,234, 268, 299, 321, 350, 374 ]
# MI = [3, 63 , 143 ,155,178 ,254, 278, 302, 331, 330, 360 ]

# plt.plot(overs , RCB ,
#          marker='o' , 
#          markerfacecolor='red',
#          markersize='10',
#          label="RCB Runs"
#          )

# plt.plot(overs, MI ,marker='D' , 
#          markerfacecolor='green',
#          markersize='8',label="MI Runs")

# plt.grid(axis="both",
#          color='grey',
#          linestyle='solid', 
#          linewidth=1,
#          alpha=0.5
#          )

# plt.xlabel("Overs")
# plt.ylabel("Runs")
# plt.legend()
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# x = np.random.randint(1,50,25)
# y = np.random.randint(1,50,25)

# plt.scatter(x,y)

# plt.show()



# import matplotlib.pyplot as plt

# overs = [1,5,10,15,20,25,30,35,40,45,50]
# RCB = [5, 53 , 123 ,165,198 ,234, 268, 299, 321, 350, 374 ]
# MI = [3, 63 , 143 ,155,178 ,254, 278, 302, 331, 330, 360 ]


# plt.plot(overs,RCB,"b*-",overs ,MI ,"g^:") 

# plt.grid(axis="both",
#          color='grey',
#          linestyle='solid', 
#          linewidth=1,
#          alpha=0.5
#          )

# plt.xlabel("Overs")
# plt.ylabel("Runs")
# plt.legend()

# plt.savefig("MI_RCB.jpg")

# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# x =  np.random.randint(1,100 , 50)
# y =  np.random.randint(1,100 , 50)
# colors = np.random.randint(1,100 , 50)
# sizes = np.random.randint(1,100 , 50)

# plt.scatter(x,y,c=colors , s=sizes , alpha=0.6)

# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# G=5
# width=0.3
# men_mean = [20,35,30,38,42]
# women_mean = [24,36,35,37,40]

# groups = np.arange(G)
# b1 = plt.bar(groups, men_mean ,width=width)
# b2 = plt.bar(groups+width , women_mean, width=width)

# def myfun(barContainer):
#   for b in barContainer:    
#     plt.text( b.get_x() , b.get_height()+ 1 ,
#              f"({int(b.get_x())},{int(b.get_height())})",
#              fontsize=7 )


# plt.xticks(groups+(width/2) ,["Grp1","Grp2","Grp3","Grp4","Grp5"])

# myfun(b1)
# myfun(b2)


# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# width=0.5
# countries = ["India","USA","China"]
# gold=np.array([51 , 27 , 45])
# silver=np.array([68 , 49 , 61])
# bronze=np.array([28 , 29 , 19])

# x = np.arange(len(countries))
# plt.bar(x , gold , width=width , color="yellow" , bottom=(silver+bronze))
# plt.bar(x , silver , width=width , color="grey", bottom=bronze )
# plt.bar(x , bronze , width=width , color="brown")

# plt.xticks(x,countries)

# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# channels = ["Email" , "Paid Ads" , "Social Media" , "Search" , "Direct"]
# visitors = [1000 , 3500 , 2500.438 , 9200 , 5340]
# # revenue = [20000 , 300500 , 251200 , 3453200 , 3455340]

# r = list(zip(channels , visitors))
# r.sort(key=lambda pair:pair[-1])

# channels_sorted , visitors_sorted = zip(*r)

# # [Expression for element in iterable]
# # colors = ["navy" if ele == max(visitors_sorted) else "yellow" for ele in visitors_sorted]
# colors = ["Red","yellow","navy","aqua" ,"aqua"]
# colors.reverse()

# print(visitors_sorted)


# bars = plt.barh(channels_sorted, visitors_sorted , color=colors, height=0.6)

# plt.bar_label(bars,padding=3,fmt="{:,.2f}")

# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# channels = ["Email" , "Paid Ads" , "Social Media" , "Search" , "Direct"]
# visitors = [1000 , 3500 , 2500 , 9200 , 5340]

# a =zip(channels , visitors)

# # print(list(a))
# print(list(zip(*a)))

# def myfun(ele):
#   return ele[-1]

# def myfun(a):
#   return len(a)


# print(channels)
# channels.sort(key=myfun) # l , s, a , h, t

# channels.sort(key=lambda ele:ele[-1]) # l , s, a , h, t

# channels.sort(key=lambda ele:len(ele)) # l , s, a , h, t

# print(channels)



# import matplotlib.pyplot as plt
# import numpy as np

# languages = ["C" ,"C++" ,"Java" ,"Python","Javascript"]

# sizes = [313 , 505 , 790 , 800, 923]
# colors = ["red","green","blue","yellow","orange"]

# index = 0
# def myfun(percentage):
#   global index
#   value=languages[index]
#   index += 1 # index = index + 1
#   return f"{value}\n{percentage:0.1f}%"


# plt.figure(figsize=[16,9])

# # %f , %d , %c , %s
# plt.pie(sizes , 
#         colors=colors , 
#         radius=1,
#         labels=languages, 
#         # autopct='%0.1f%%',
#         autopct=myfun,
#         explode=[0,0,0,0,0.05] , 
#         # shadow=True,
#         # startangle=0,
#         textprops={"fontsize":8},
#         wedgeprops={"edgecolor":"black","linewidth":3},
#         counterclock=True

#         )



# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np
# import random

# marks = np.random.randint(0,100 , size=50)
# marks = random.sample(range(1,100),k=50)
# print(marks)


# plt.hist(marks,bins=5)
# plt.hist(marks,bins=[0,25,50,75,100] , color="navy",edgecolor='black')
# a , b , bars = plt.hist(marks,bins=[0,25,50,75,100] , color="navy",edgecolor='black', cumulative=True)
# a , b , bars = plt.hist(marks,
#                         bins=[0,25,50,75,100] , 
#                         color="navy",
#                         edgecolor='black',
#                         rwidth=0.75                        
#                         )


# plt.bar_label(bars)
# plt.xticks([0,25,50,75,100])

# plt.show()



# import matplotlib.pyplot as plt
# import numpy as np
# def createPieChart():
#   languages = ["C" ,"C++" ,"Java" ,"Python","Javascript"]

#   sizes = [313 , 505 , 790 , 800, 923]
#   colors = ["red","green","blue","yellow","orange"]

#   index = 0
#   def myfun(percentage):
#     nonlocal index
#     value=languages[index]
#     index += 1 # index = index + 1
#     return f"{value}\n{percentage:0.1f}%"


#   plt.figure(figsize=[16,9])

#   # %f , %d , %c , %s
#   plt.pie(sizes , 
#           colors=colors , 
#           radius=1,
#           labels=languages, 
#           # autopct='%0.1f%%',
#           autopct=myfun,
#           explode=[0,0,0,0,0.05] , 
#           shadow=True,
#           startangle=0,
#           textprops={"fontsize":8},
#           wedgeprops={"edgecolor":"black","linewidth":3},
#           counterclock=True

#          )



#   plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# # employee_Salary = [50, 40,60, 75, 56, 78, 72, 67, 58 , 90]

# employee_Salary = [
#   [56,78,34,80,99],
#   [55,65,45,67,87],
#   [76,71,24,40,89],
# ]

# print(employee_Salary)


# plt.boxplot(employee_Salary , 
#             showmeans=True , 
#             showfliers=True, 
#             whis=1.5, 
#             notch=False,
#             patch_artist=True
#             )
# plt.show()

# lst = [34,24,24,3,64,5,23,1,322,536,47]

# l2 = []
# for ele in lst:
#   if ele >=100:
#     l2.append(ele)
# l2 = [ele>100 for ele in lst] #[34 , 24]

# print(l2)


# import matplotlib.pyplot as plt
# import numpy as np


# data =  np.random.randint(1, 100 , (5,5))
# print(data)
# plt.imshow(data) # HeatMap
# plt.colorbar()
# plt.xticks([0,1,2,3,4],["Maths","Phy","Chem","Hindi","Eng"])
# plt.yticks([0,1,2,3,4],["Sachin","Rahul","Yuvi","Robin","Anil"])
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np


# sales =  np.random.randint(1000, 9999 , 12)
# print(sales)
# months = ["Jan","Feb","Mar","Apr","May","June","July","Aug","Sept","Oct","Nov","Dec"]


# plt.plot(months,sales)
# plt.fill_between(months , 
#                  sales , 
#                  color="grey" , 
#                  alpha=0.5,
#                  where=[s>5000 for s in sales])

# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# import BarChart
# import PieChart

# cols=2 , row=2
# plt.subplot(row , col , pos)
# plt.subplot(2 , 2 , 1) # First
# plt.subplot(2 , 2 , 2) # Second
# plt.subplot(2 , 2 , 3) # Third
# plt.subplot(2 , 2 , 4) # Fourth


# sales =  np.random.randint(1000, 9999 , 12)
# print(sales)
# months = ["Jan","Feb","Mar","Apr","May","June","July","Aug","Sept","Oct","Nov","Dec"]

# rows, cols = 2 , 2

# plt.figure(figsize=(12,8))

# plt.subplot(rows,cols,1)
# plt.plot(months , sales)

# plt.subplot(rows,cols,2)
# plt.plot(months , sales)

# plt.subplot(rows,cols,3)
# BarChart.createBarChart()

# plt.subplot(rows,cols,4)
# PieChart.createPieChart()





# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# import BarChart
# import PieChart



# sales =  np.random.randint(1000, 9999 , 12)
# print(sales)
# months = ["Jan","Feb","Mar","Apr","May","June","July","Aug","Sept","Oct","Nov","Dec"]

# rows, cols = 2 , 2

# plt.figure(figsize=(12,8))

# plt.subplot(rows,cols,1)
# plt.plot(months , sales)

# plt.subplot(rows,cols,2)
# PieChart.createPieChart()

# plt.subplot(rows,cols,(3,4))
# BarChart.createBarChart()







# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np
# def createBarChart():
#   G=5
#   width=0.3
#   men_mean = [20,35,30,38,42]
#   women_mean = [24,36,35,37,40]

#   groups = np.arange(G)
#   b1 = plt.bar(groups, men_mean ,width=width)
#   b2 = plt.bar(groups+width , women_mean, width=width)
#   def myfun(barContainer):
#     for b in barContainer:    
#       plt.text( b.get_x() , b.get_height()+ 1 ,
#               f"({int(b.get_x())},{int(b.get_height())})",
#               fontsize=7 )
#   plt.xticks(groups+(width/2) ,["Grp1","Grp2","Grp3","Grp4","Grp5"])
#   myfun(b1)
#   myfun(b2)

  

import matplotlib.pyplot as plt
import numpy as np
def createPieChart():
  languages = ["C" ,"C++" ,"Java" ,"Python","Javascript"]

  sizes = [313 , 505 , 790 , 800, 923]
  colors = ["red","green","blue","yellow","orange"]

  index = 0
  def myfun(percentage):
    nonlocal index
    value=languages[index]
    index += 1 # index = index + 1
    return f"{value}\n{percentage:0.1f}%" 

  # %f , %d , %c , %s
  plt.pie(sizes , 
          colors=colors , 
          radius=1,
          labels=languages, 
          # autopct='%0.1f%%',
          autopct=myfun,
          explode=[0,0,0,0,0.05] , 
          shadow=True,
          startangle=0,
          textprops={"fontsize":8},
          wedgeprops={"edgecolor":"black","linewidth":3},
          counterclock=True

          )



plt.show()

