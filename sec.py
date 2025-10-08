# import pandas as pd

# dataa = {'Name': ['Alice', 'Bob'], 'Age': [25, 30]}
# df = pd.DataFrame(dataa)
# print(df)

# # import pandas as pd

# # Create a Series
# # s = pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])
# # print(s)

# # only bob
# j = df[df['Age'] > 26 ]
# print(j)

# df['salary'] = [6000,8000]
# print(df)

# print(df.dtypes)

import pandas as pd
import seaborn as sns
import matplotlib as plt

# importer data qui tu veut analyser
df = pd.read_csv(r".\archivee\world_population.csv")

# showing the data
print(df)

# le type des colon (int - object - bool...)
# print(df.dtypes)

##### how many digit after ,
# pd.set_option('display.float_format' , lambda x: '%.2f' % x)


# get info about data set
# df.info()



# gives you a description about your data
# print(df.describe())



# how much many values are missing (mkyninch)
# print(df.isnull().sum())


# shows you unique values (t3awd mra whda) 
# print(df.nunique())



# tartib (for exemple (1970 popylation) ascending=tasa3odi || -- if asc=true: || mn sghir kbir || -else: mn kbir sghir    )
# print(df.sort_values(by='1970 population' ,ascending=False).head(10))



# corrulation between columns ( irtibat )
# print(df.corr())




## to shohw a heat map of the porruption
# sns.heatmap(df.corr(), annot=  True)
# plt.rcParams['figure.figsize']=(10,7)
# plt.show()




# to show only continents
# df.groupby('continent').mean()



# to show u only data of 1 cony=tinent (e.x:oceania)
# d = df[df['continent'].str.contains('oceania')]
# print(d)




# les colone ki wliw les lignes et vice versa
# df2 = df.transpose()
# print(df2)



# kat3ti diagram || gives a diagram
# df.plot()



