# analysis.py
#
# This script performs a data analysis on a developer survey dataset to uncover key
# trends related to languages, tools, compensation, experience, and remote work.
#
# It was created in collaboration with an AI to demonstrate a modern, collaborative
# data analysis workflow.

import pandas as pd
import matplotlib.pyplot as plt

# --- Step 1: Load the Dataset ---
# The dataset is a trimmed version of a developer survey.
try:
    df = pd.read_csv("survey_data_24_trimmed_version.csv")
    print("Dataset loaded successfully.\n")
except FileNotFoundError:
    print("Error: The file 'survey_data_24_trimmed_version.csv' was not found. Please ensure it is in the same directory as this script.")
    exit()

# --- Step 2: Analyze Language and Tool Popularity ---
# This function counts the occurrences of items in a semicolon-separated column.
def count_occurrences(dataframe, column_name):
    # Drop rows with missing values in the specified column
    df_clean = dataframe.dropna(subset=[column_name])
    
    # Split the strings by semicolon and flatten the list
    items_list = df_clean[column_name].str.split(';').explode()
    
    # Count the occurrences and return the sorted results
    return items_list.value_counts()

print("--- Analysis of Popular Languages and Tools ---")

# Get and print the most popular languages
popular_languages = count_occurrences(df, 'Language_Have_Worked_With')
print("Most Popular Languages:")
print(popular_languages.head(10))

# Get and print the most popular tools and technologies
popular_tools = count_occurrences(df, 'Tools_Tech_Have_Worked_With')
print("\nMost Popular Tools and Technologies:")
print(popular_tools.head(10))

# Get and print the most popular tools among Python developers
python_developers = df[df['Language_Have_Worked_With'].str.contains('Python', na=False)]
python_tools = count_occurrences(python_developers, 'Tools_Tech_Have_Worked_With')
print("\nMost Popular Tools among Python Developers:")
print(python_tools.head(10))

# Get and print the most popular tools among JavaScript developers
javascript_developers = df[df['Language_Have_Worked_With'].str.contains('JavaScript', na=False)]
javascript_tools = count_occurrences(javascript_developers, 'Tools_Tech_Have_Worked_With')
print("\nMost Popular Tools among JavaScript Developers:")
print(javascript_tools.head(10))
print("-" * 40)


# --- Step 3: Geographic and Demographic Analysis ---
print("\n--- Geographic and Demographic Analysis ---")

# Convert 'Years_Code_Pro' to numeric for analysis
df['Years_Code_Pro'] = pd.to_numeric(df['Years_Code_Pro'], errors='coerce')

# Analyze compensation by country (Top 10)
top_countries = df['Country'].value_counts().head(10).index
df_top_countries = df[df['Country'].isin(top_countries)].copy()
avg_comp_by_country = df_top_countries.groupby('Country')['Converted_Comp_Yearly'].mean().sort_values(ascending=False)

print("\nAverage Yearly Compensation by Country (Top 10):")
print(avg_comp_by_country)

# Plotting average compensation by country
plt.figure(figsize=(12, 8))
avg_comp_by_country.plot(kind='barh', color='skyblue')
plt.title('Average Yearly Compensation by Country (Top 10 Countries)')
plt.xlabel('Average Yearly Compensation')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig('avg_comp_by_country.png')
print("Saved chart: avg_comp_by_country.png")
plt.close()


# Analyze compensation by age group
avg_comp_by_age = df.groupby('Age')['Converted_Comp_Yearly'].mean().reindex(['Under 18 years old', '18-24 years old', '25-34 years old', '35-44 years old', '45-54 years old', '55-64 years old', '65 years or older'])
print("\nAverage Yearly Compensation by Age Group:")
print(avg_comp_by_age)

# Plotting average compensation by age
plt.figure(figsize=(12, 8))
avg_comp_by_age.plot(kind='bar', color='lightgreen')
plt.title('Average Yearly Compensation by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Average Yearly Compensation')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('avg_comp_by_age.png')
print("Saved chart: avg_comp_by_age.png")
plt.close()

# Analyze professional experience by age group
avg_exp_by_age = df.groupby('Age')['Years_Code_Pro'].mean().reindex(['Under 18 years old', '18-24 years old', '25-34 years old', '35-44 years old', '45-54 years old', '55-64 years old', '65 years or older'])
print("\nAverage Years of Professional Coding Experience by Age Group:")
print(avg_exp_by_age)

# Plotting average experience by age
plt.figure(figsize=(12, 8))
avg_exp_by_age.plot(kind='bar', color='salmon')
plt.title('Average Years of Professional Coding Experience by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Average Years of Professional Coding')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('avg_exp_by_age.png')
print("Saved chart: avg_exp_by_age.png")
plt.close()
print("-" * 40)


# --- Step 4: Remote Work Trends Analysis ---
print("\n--- Remote Work Trends Analysis ---")

# Distribution of Remote_Work arrangements
remote_work_distribution = df['Remote_Work'].value_counts(normalize=True)
print("Distribution of Remote Work Arrangements (Proportion):")
print(remote_work_distribution)

# Analyze compensation by remote work arrangement
avg_comp_by_remote = df.groupby('Remote_Work')['Converted_Comp_Yearly'].mean().sort_values(ascending=False)
print("\nAverage Yearly Compensation by Remote Work Arrangement:")
print(avg_comp_by_remote)

# Plotting average compensation by remote work arrangement
plt.figure(figsize=(10, 6))
avg_comp_by_remote.plot(kind='bar', color=['skyblue', 'salmon', 'lightgreen'])
plt.title('Average Yearly Compensation by Remote Work Arrangement')
plt.xlabel('Remote Work Arrangement')
plt.ylabel('Average Yearly Compensation')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('avg_comp_by_remote.png')
print("Saved chart: avg_comp_by_remote.png")
plt.close()

# Analyze professional experience by remote work arrangement
avg_exp_by_remote = df.groupby('Remote_Work')['Years_Code_Pro'].mean().sort_values(ascending=False)
print("\nAverage Years of Professional Coding Experience by Remote Work Arrangement:")
print(avg_exp_by_remote)

# Plotting average experience by remote work arrangement
plt.figure(figsize=(10, 6))
avg_exp_by_remote.plot(kind='bar', color=['skyblue', 'salmon', 'lightgreen'])
plt.title('Average Years of Professional Coding Experience by Remote Work Arrangement')
plt.xlabel('Remote Work Arrangement')
plt.ylabel('Average Years of Professional Coding Experience')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('avg_exp_by_remote.png')
print("Saved chart: avg_exp_by_remote.png")
plt.close()
print("-" * 40)

print("\nAnalysis complete. All charts and data have been generated.")
