# traffic_accident_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load dataset
df = pd.read_csv(r'T:\task 5\US_Accidents_March23.csv')

# Convert Start_Time to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')

# Drop rows with missing required values (only for columns that exist)
required_columns = ['Start_Time', 'Weather_Condition', 'Visibility(mi)']
existing_columns = [col for col in required_columns if col in df.columns]
df = df.dropna(subset=existing_columns)

# Ensure Visibility is numeric
if 'Visibility(mi)' in df.columns:
    df['Visibility(mi)'] = pd.to_numeric(df['Visibility(mi)'], errors='coerce')

# Extract hour and day of week
df['Hour'] = df['Start_Time'].dt.hour
df['Day_of_Week'] = df['Start_Time'].dt.day_name()

# Accident count by time of day
plt.figure(figsize=(10, 6))
sns.countplot(x='Hour', data=df, palette='viridis')
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.savefig("accidents_by_hour.png")
plt.close()

# Accident count by weather condition (top 10)
plt.figure(figsize=(12, 6))
top_weather = df['Weather_Condition'].value_counts().nlargest(10).index
sns.countplot(data=df[df['Weather_Condition'].isin(top_weather)],
              x='Weather_Condition', order=top_weather, palette='coolwarm')
plt.title("Top 10 Weather Conditions in Accidents")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("accidents_by_weather.png")
plt.close()

# Visibility categories
if 'Visibility(mi)' in df.columns:
    df['Visibility_Category'] = pd.cut(df['Visibility(mi)'],
                                       bins=[-1, 1, 3, 5, 10, 50],
                                       labels=['Very Low', 'Low', 'Moderate', 'Good', 'Very Good'])
    plt.figure(figsize=(8, 5))
    sns.countplot(x='Visibility_Category', data=df, palette='magma')
    plt.title("Accidents by Visibility Category")
    plt.tight_layout()
    plt.savefig("accidents_by_visibility.png")
    plt.close()

# Accident hotspots
fig = px.scatter_mapbox(df.sample(min(10000, len(df))), 
                        lat="Start_Lat", lon="Start_Lng",
                        color="Severity", size_max=10, zoom=3,
                        mapbox_style="carto-positron",
                        title="Accident Hotspots in US")
fig.write_html("accident_hotspots.html")

print("✅ Analysis complete! Visualizations saved as PNG/HTML files.")
