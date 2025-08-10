# netflix_data_visualization_clean.py
import os, re, pandas as pd, matplotlib.pyplot as plt, seaborn as sns

sns.set(style="whitegrid")
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "netflix_titles.csv")

# 1) Read raw lines
with open(csv_path, "r", encoding="utf-8") as f:
    lines = [ln.rstrip("\n") for ln in f if ln.strip()]

# header and expected column count
header = lines[0].split(",")
ncols = len(header)

rows = []
date_pattern = re.compile(r'([A-Za-z]+ \d{1,2}), (\d{4})')  # matches "September 1, 2010"

for ln in lines[1:]:
    # temporarily replace the comma inside date strings so splitting won't break columns
    fixed = date_pattern.sub(r'\1@@\2', ln)
    parts = fixed.split(",")
    # if description or other fields included commas, join extra parts into the last column
    if len(parts) > ncols:
        parts = parts[: ncols - 1] + [",".join(parts[ncols - 1 :])]
    # if fewer columns, pad with empty strings
    if len(parts) < ncols:
        parts = parts + [""] * (ncols - len(parts))
    # restore date comma inside date_added column (header index of date_added)
    try:
        date_idx = header.index("date_added")
        parts[date_idx] = parts[date_idx].replace("@@", ", ")
    except ValueError:
        pass
    rows.append(parts)

# 2) Build DataFrame
df = pd.DataFrame(rows, columns=header)

# 3) Ensure 'country' column exists and fill invalid values
if 'country' not in df.columns:
    df['country'] = 'Unknown'

# If some rows have date-like values in the country column, replace them with Unknown
months = re.compile(r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\b', re.I)
mask_dates_in_country = df['country'].astype(str).str.contains(months)
df.loc[mask_dates_in_country, 'country'] = 'Unknown'

# Replace empty strings / blanks with Unknown
df['country'] = df['country'].replace('', 'Unknown').fillna('Unknown')

# 4) Create a main_country (first country if multiple)
df['main_country'] = df['country'].astype(str).apply(lambda x: x.split(',')[0].strip() if x.strip() else 'Unknown')

# 5) Ensure release_year column exists and is numeric
if 'release_year' not in df.columns or not df['release_year'].dtype.kind in 'iufc':
    if 'date_added' in df.columns:
        df['release_year'] = pd.to_datetime(df['date_added'], errors='coerce').dt.year.fillna(0).astype(int)
    else:
        df['release_year'] = pd.to_numeric(df.get('release_year', 0), errors='coerce').fillna(0).astype(int)

# 6) Fill type if missing
df['type'] = df['type'].fillna('Unknown')

# quick sanity print (useful if still wrong)
print("Columns:", list(df.columns))
print(df[['show_id','type','title','country','date_added','release_year']].head(6))

# 7) Plotting: 3 charts side by side
fig, axs = plt.subplots(1, 3, figsize=(18,6))

sns.countplot(data=df, x='type', palette="pastel", ax=axs[0])
axs[0].set_title("Content Type Distribution")
axs[0].set_xlabel("Type")
axs[0].set_ylabel("Count")
axs[0].tick_params(axis='x', rotation=0)

releases_per_year = df['release_year'].value_counts().sort_index()
releases_per_year = releases_per_year[releases_per_year.index > 1900]  # filter out bad years
if len(releases_per_year) > 0:
    sns.barplot(x=releases_per_year.index, y=releases_per_year.values, color="skyblue", ax=axs[1])
    axs[1].set_title("Number of Releases per Year")
    axs[1].set_xlabel("Year")
    axs[1].set_ylabel("Count")
    axs[1].tick_params(axis='x', rotation=45)
else:
    axs[1].text(0.5,0.5,"No release_year data", ha='center')
    axs[1].set_axis_off()

top_countries = df['main_country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index, palette="coolwarm", ax=axs[2])
axs[2].set_title("Top 10 Countries by Titles")
axs[2].set_xlabel("Count")
axs[2].set_ylabel("Country")

plt.tight_layout()
plt.show()
