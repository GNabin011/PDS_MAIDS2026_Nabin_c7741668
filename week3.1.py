import pandas as pd
import numpy as np
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import seaborn as sns

df = sns.load_dataset('tips')
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())


#Task 2 Selection and Indexing
df[['total_bill','tip','day','time']].head()
print(df[['total_bill','tip','day','time']].head())

print(df.iloc[0])
print(df.iloc[10:20])
print(df.loc[0:5, ['total_bill', 'tip']])

#Mini Task
print(df.tail(5))
print(df.loc[20:30, ['total_bill', 'size']])


#Filtering and Indexing
print(df[df['day'] == 'Sun'])
print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])

print(df.query("day == 'Sun' and total_bill > 20"))
print(df[(df['time'] == 'Dinner') &( df['total_bill']>25)])
print(df.query("time == 'Dinner' and total_bill>25").shape)

print(df.describe())
print(df.groupby('day')['tip'].mean())
print(df.groupby('sex')[['total_bill', 'tip']].mean())
print(df.groupby('smoker')['total_bill'].mean())
print(df.groupby('time')['total_bill'].mean())
print(df.groupby('total_bill')['total_bill'].mean())