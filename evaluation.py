import time
import json
import pandas as pd
from ai_analysis import generate_analysis

# Define five neighborhood comparison cases
test_cases = [
    ("11101", "10021"),
    ("11211", "10451"),
    ("10301", "11101"),
    ("10021", "11211"),
    ("10451", "10301")
]

# Define required report sections
required_sections = [
    "Neighborhood Overview",
    "Key Differences",
    "Practical Considerations",
    "Data Limitations"
]

results = []

# Run all evaluation cases
for i, (zip1, zip2) in enumerate(test_cases, start=1):

    print(f"\nRunning Test {i}: {zip1} vs {zip2}")

    start_time = time.time()

    try:
        result = generate_analysis(zip1, zip2)

        elapsed = round(time.time() - start_time, 2)
        report = result["analysis"]

        # Check report completeness
        sections_found = sum(
            section.lower() in report.lower()
            for section in required_sections
        )

        # Check whether data limitations are included
        limitations_found = (
            "data limitations" in report.lower()
        )

        results.append({
            "test_id": i,
            "zip1": zip1,
            "zip2": zip2,
            "model": result["model"],
            "generation_success": True,
            "response_time_seconds": elapsed,
            "sections_found": sections_found,
            "completeness_score": sections_found / 4,
            "limitations_section_present": limitations_found,
            "numerical_accuracy": "Pending manual review",
            "groundedness": "Pending manual review",
            "reference_data": json.dumps(result["data"]),
            "generated_report": report
        })

        print("Generation: Success")
        print("Response time:", elapsed, "seconds")
        print("Sections found:", sections_found, "/ 4")

    except Exception as e:

        results.append({
            "test_id": i,
            "zip1": zip1,
            "zip2": zip2,
            "generation_success": False,
            "response_time_seconds": round(
                time.time() - start_time, 2
            ),
            "error": type(e).__name__
        })

        print("Generation: Failed")

    # Save results after each test
    pd.DataFrame(results).to_csv(
        "evaluation_results.csv",
        index=False
    )

    # Pause between API requests
    if i < len(test_cases):
        time.sleep(5)


# Display evaluation summary
evaluation_df = pd.DataFrame(results)

print("\nEvaluation Summary")
print("------------------")

print("Total tests:", len(evaluation_df))

print(
    "Successful generations:",
    evaluation_df["generation_success"].sum()
)

print(
    "Success rate:",
    evaluation_df["generation_success"].mean() * 100,
    "%"
)

print(
    "Average response time:",
    round(evaluation_df["response_time_seconds"].mean(), 2),
    "seconds"
)

print("\nResults saved to evaluation_results.csv")
