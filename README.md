# Traffic Accident Data Analysis

## 📌 Overview
This project analyzes **US traffic accident data** to identify patterns related to:
- **Road conditions**
- **Weather conditions**
- **Time of day**
- **Visibility levels**
- **Geographic accident hotspots**

The analysis generates visualizations for:
- Accidents by hour of the day
- Accidents under different weather conditions
- Accidents categorized by visibility
- Interactive map showing accident hotspots

---

## 📂 Dataset
The dataset used is **US_Accidents_March23.csv**, which is too large to commit to GitHub.  
Instead, you can download it from:  
🔗 [US Accidents Dataset (Kaggle)](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)

After downloading:
1. Place the CSV file in the `T:\task 5\` directory (or update the script path accordingly).
2. Make sure the filename remains **US_Accidents_March23.csv**.

---

## 🛠 Requirements
Install the required Python libraries before running the script:

```bash
pip install pandas matplotlib seaborn plotly

▶ How to Run
Run the analysis script:

bash
Copy
Edit
python traffic_accident_analysis.py
📊 Output
The script will generate the following files:

accidents_by_hour.png → Bar chart of accidents by time of day

accidents_by_weather.png → Top 10 weather conditions in accidents

accidents_by_visibility.png → Accidents categorized by visibility

accident_hotspots.html → Interactive accident hotspot map (open in a browser)

📬 Author
Tanmay Gupta
Data Science Intern
