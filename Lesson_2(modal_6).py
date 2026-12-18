import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('titanic.csv')
df.head()

sub_df = df[df['Age'].between(20, 30)]

mean_fare = sub_df['Fare'].mean()
median_fare = sub_df['Fare'].median()
min_fare = sub_df['Fare'].min()
max_fare = sub_df['Fare'].max()

print(f"Количество пассажиров (20–30 лет): {len(sub_df)}")
print(f"Средняя цена билета: {mean_fare:.2f}")
print(f"Медианная цена билета: {median_fare:.2f}")
print(f"Минимальная цена билета: {min_fare:.2f}")
print(f"Максимальная цена билета: {max_fare:.2f}")

plt.figure(figsize=(8, 5))

sns.violinplot(data=sub_df, x='Sex', y='Fare', palette='Set2', cut=0)

plt.title('Распределение цены за билет по полу (возраст 20–30 лет)')
plt.xlabel('Пол')
plt.ylabel('Цена билета (Fare)')
plt.grid(axis='y', linestyle='--', alpha=0.6)

plt.show()
