from src.utils import load_usage_with_departments

def identify_dept_with_most_CSV_XSLX_files():
    """
    Write a file to find out which department has stored the most .csv & .xlsx files. Print the department name and total number of .csv & .xlsx files stored.
    """
    # Load merged usage and department data
    usage_with_dept = load_usage_with_departments()

    # Filter for .csv and .xlsx files
    filtered = usage_with_dept[usage_with_dept["filetype"].isin([".csv", ".xlsx"])]

    if filtered.empty:
        print("No .csv or .xlsx files found in the dataset.")
        return

    # Group by department and count the number of .csv and .xlsx files per department
    dept_counts = (
        filtered
        .groupby("dept", as_index=False)
        .size()
        .rename(columns={"size": "file_count"})
    )

    # Identify the department with the most .csv and .xlsx files
    top_row = dept_counts.loc[dept_counts["file_count"].idxmax()]
    top_dept = top_row["dept"]
    top_count = top_row["file_count"]

    print(
        f"The department with the most .csv and .xlsx files stored is {top_dept} "
        f"with a total of {top_count} files stored."
    )

if __name__ == "__main__":
    identify_dept_with_most_CSV_XSLX_files()