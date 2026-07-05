import pandas as pd

CHUNK_SIZE = 100000
SAMPLE_PER_CHUNK = 7000

chunks = []

print("Creating dashboard dataset...")

for chunk in pd.read_csv(
    "dataset/clean_retail_sales.csv",
    chunksize=CHUNK_SIZE
):

    chunks.append(
        chunk.sample(
            min(SAMPLE_PER_CHUNK, len(chunk)),
            random_state=42
        )
    )

dashboard_df = pd.concat(chunks)

dashboard_df.to_csv(
    "dataset/dashboard_data.csv",
    index=False
)

print("Dashboard dataset created!")
print(dashboard_df.shape)