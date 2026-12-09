import pandas as pd
import numpy as np
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import seaborn as sns

df = sns.load_dataset('titanic')

#Task 1
print(df.head())
print(df.shape)
print(df.columns)
print(df.head(5))
print(df.isna().sum())
print(df.isnull().sum())
print(df['age'] == df['age'].fillna(df['age'].median()))

#Task 3
print(df.groupby('sex')['survived'].mean())
print(df.groupby('class')['survived'].mean())
print(df.groupby('embark_town')['survived'].mean())

#Task 4
#print(df.query("sex == 'female' and "pclass == 1))
#print(df[(df['sex'] == 'female') & (df['pclass'] == 1)])
female_count = len(df[(df['sex'] == 'female') & (df['pclass'] == 1)])
print(female_count)

children = df[df['age'] < 16]
children_survival_rate = children['survived'].mean()
print(children_survival_rate * 100)
survival_rate_thirdclass = df.query("sex =='male' and pclass == 3")
print(survival_rate_thirdclass['survived'].mean() * 100)


#Task 5
df['age_group'] = np.where(df['age'] < 16, 'child', 'adult')
# Compute survival rate by age_group
survival_by_age_group = df.groupby('age_group')['survived'].mean() * 100
print(survival_by_age_group)

#Task 6
# Group by class (pclass) and sex, then compute count and survival rate percentage
summary_table = df.groupby(['pclass', 'sex']).agg(
    passenger_count=('survived', 'count'),
    survival_rate=('survived', lambda x: x.mean() * 100)
).reset_index()

# Sort the results by survival rate in descending order
summary_table = summary_table.sort_values(by='survival_rate', ascending=False)
print(summary_table)

#Task 7
# Create the final DataFrame grouped by sex and class
final_df = df.groupby(['sex', 'pclass']).agg(
    passenger_count1=('survived', 'count'),
    survival_rate1=('survived', lambda x: x.mean() * 100)
).reset_index()

# Sort by survival_rate descending
final_df = final_df.sort_values(by= 'survival_rate1', ascending= False)

final_df = final_df.rename(columns= {'pclass': 'class'})
print(final_df)