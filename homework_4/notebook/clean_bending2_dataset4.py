import pandas as pd

# clean dataset 4 due to missing comma delimeters

input_file = "../data/bending2/dataset4.csv"
output_file = "clean.csv"

# column names from the header description
cols = [
    "time",
    "avg_rss12",
    "var_rss12",
    "avg_rss13",
    "var_rss13",
    "avg_rss23",
    "var_rss23"
]

# read the file (whitespace separated)
df = pd.read_csv(
    input_file,
    skiprows=5,
    sep=r"\s+",
    engine="python",
    header=None,
    names=cols
)

# write to proper comma-separated csv
df.to_csv(output_file, index=False)

print("Clean CSV saved to:", output_file)