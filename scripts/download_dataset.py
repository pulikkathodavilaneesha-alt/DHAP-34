from datasets import load_dataset

ds = load_dataset("rtweera/customer_care_emails")

df = ds["train"].to_pandas()

df.to_csv(
    "data/customer_care_emails.csv",
    index=False
)

print("Dataset downloaded successfully!")
print("Total records:", len(df))
print("Columns:", list(df.columns))