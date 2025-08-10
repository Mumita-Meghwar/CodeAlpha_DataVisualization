# Task 3 – Netflix Data Visualization

This task focuses on **data visualization** using the Netflix Movies and TV Shows dataset.

##  Objective
The goal is to clean and visualize Netflix dataset to:
- Show **content type distribution** (Movies vs TV Shows)
- Show **number of releases per year**
- Show **top 10 countries by number of titles**

##  Dataset
The dataset used is **`netflix_titles.csv`**, which contains information about shows, movies, release years, countries, and more.

##  Steps Performed
1. **Load dataset** from the same folder.
2. **Fix broken CSV structure** caused by commas inside `date_added` values.
3. **Clean data**:
   - Fill missing `country` values with `"Unknown"`.
   - Remove invalid country values (dates accidentally placed in the `country` column).
   - Extract first country as `main_country`.
4. **Visualizations**:
   - **Content Type Distribution** – Count plot of Movies vs TV Shows.
   - **Number of Releases per Year** – Bar plot showing releases across years.
   - **Top 10 Countries by Titles** – Bar plot of countries producing the most content.

##  Tools & Libraries
- Python 3.x
- Pandas
- Matplotlib
- Seaborn

##  How to Run
```bash
python netflix_data_visualization_clean.py

##  Output

Running the script will display:

    Content Type Distribution chart.

    Releases per Year chart.

    Top 10 Countries by Titles chart.