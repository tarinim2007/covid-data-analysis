import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("https://raw.githubusercontent.com/datasets/covid-19/main/data/countries-aggregated.csv")

df['Date'] = pd.to_datetime(df['Date'])
df = df.drop_duplicates()

india_df = df[df['Country'] == 'India']

latest_date = india_df['Date'].max()
latest_data = india_df[india_df['Date'] == latest_date]

print(latest_data[['Confirmed', 'Recovered', 'Deaths']])

plt.figure()
plt.plot(india_df['Date'], india_df['Confirmed'])
plt.title("COVID-19 Confirmed Cases in India")
plt.xlabel("Date")
plt.ylabel("Confirmed Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure()
plt.plot(india_df['Date'], india_df['Deaths'])
plt.title("COVID-19 Deaths in India")
plt.xlabel("Date")
plt.ylabel("Deaths")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure()
plt.plot(india_df['Date'], india_df['Recovered'])
plt.title("COVID-19 Recoveries in India")
plt.xlabel("Date")
plt.ylabel("Recovered")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

labels = ['Confirmed', 'Recovered', 'Deaths']
values = [
    int(latest_data['Confirmed'].values[0]),
    int(latest_data['Recovered'].values[0]),
    int(latest_data['Deaths'].values[0])
]

plt.figure()
plt.bar(labels, values)
plt.title("COVID-19 Comparison (India - Latest)")
plt.ylabel("Number of Cases")
plt.tight_layout()
plt.show()

india_df.to_csv("india_covid_cleaned.csv", index=False)

print("Project Completed Successfully!")