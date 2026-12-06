import pandas as pd
from pathlib import Path

# Load neighborhood complaint data
DATA_PATH = Path(__file__).resolve().parent / "neighborhood_data.csv"
df = pd.read_csv(DATA_PATH, dtype={"zip_code": str})


# Get all available neighborhoods
def get_neighborhoods():
    return (
        df[["zip_code", "neighborhood"]]
        .drop_duplicates()
        .to_dict(orient="records")
    )


# Get complaint statistics for one neighborhood
def get_neighborhood_stats(zip_code):
    data = df[df["zip_code"] == str(zip_code)]

    if data.empty:
        raise ValueError("Invalid ZIP code")

    return {
        "zip_code": str(zip_code),
        "neighborhood": data["neighborhood"].iloc[0],
        "total_complaints": int(data["total_complaints"].iloc[0]),
        "categories": data[
            ["category", "complaint_count", "percentage"]
        ].to_dict(orient="records")
    }


# Compare two neighborhoods
def compare_neighborhoods(zip1, zip2):

    if str(zip1) == str(zip2):
        raise ValueError("Please select two different neighborhoods")

    area1 = get_neighborhood_stats(zip1)
    area2 = get_neighborhood_stats(zip2)

    comparison = []

    # Compare each complaint category
    for item1 in area1["categories"]:
        for item2 in area2["categories"]:

            if item1["category"] == item2["category"]:

                comparison.append({
                    "category": item1["category"],
                    "area1_count": item1["complaint_count"],
                    "area2_count": item2["complaint_count"],
                    "area1_percentage": item1["percentage"],
                    "area2_percentage": item2["percentage"],
                    "percentage_point_difference": round(
                        item1["percentage"] - item2["percentage"], 2
                    )
                })

    return {
        "neighborhood_1": area1,
        "neighborhood_2": area2,
        "comparison": comparison
    }


# Test the comparison function
if __name__ == "__main__":
    import json

    result = compare_neighborhoods("11101", "10021")

    print(json.dumps(result, indent=4))
