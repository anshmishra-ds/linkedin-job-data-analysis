import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('linkedin_jobs.csv')

print("--- Real LinkedIn Data Loaded Successfully ---")
print(df.head()) 

apps_by_country = df.groupby('Country')['Applications'].sum()
print("\n--- Total Applications by Country ---")
print(apps_by_country)

job_type_counts = df['Job_Type'].value_counts()
job_type_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99'])

plt.title('Distribution of LinkedIn Job Types')
plt.ylabel('') 
plt.tight_layout()
plt.show()
print("\n" + "="*40)
print("   ADVANCED FILTERING & INSIGHTS")
print("="*40)

country_apps = df.groupby('Country')['Applications'].sum().sort_values(ascending=False)
print("\n[1] Total Applications by Country (Highest to Lowest):")
print(country_apps)

tech_giants = df[df['Company'].isin(['Google', 'OpenAI'])]
print("\n[2] Jobs available in Google & OpenAI:")
print(tech_giants[['Job_Title', 'Company', 'Job_Type', 'Applications']])

high_competition = df[df['Applications'] > 200]
print("\n[3] High Competition Jobs (>200 Applications):")
print(high_competition[['Job_Title', 'Company', 'Country', 'Applications']])