from src.utils import read_datafile
import pandas as pd

def find_department_with_most_files():
    """
    Identifies the department that has stored the most files in the last 3 years and prints the department name and total number of files stored.
    """
    # Load the data
    usage_df = read_datafile("usage")
    users_df = read_datafile("users")

    # Convert date_uploaded to datetime
    usage_df["date_uploaded"] = pd.to_datetime(usage_df["date_uploaded"])
    
    # Filter usage data to last 3 years
    cutoff = pd.Timestamp.today() - pd.DateOffset(years=3)
    usage_df = usage_df[usage_df["date_uploaded"] >= cutoff]

    # Merge usage with users on user_id to get department information
    merged = usage_df.merge(users_df, on="user_id")

    # Count total files stored by each department
    dept_counts = (
        merged
        .groupby("dept", as_index=False)
        .size()
        .rename(columns={"size": "file_count"})
    )

    # Identify the department with the most files stored
    top_dept_row = dept_counts.loc[dept_counts["file_count"].idxmax()]
    top_dept_name = top_dept_row["dept"]
    top_dept_files = top_dept_row["file_count"]

    print(
        f"The department with the most files stored in the last 3 years is {top_dept_name} "
        f"with a total of {top_dept_files} files stored."
    )

if __name__ == "__main__":
    find_department_with_most_files()