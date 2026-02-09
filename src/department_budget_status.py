from src.utils import read_datafile, load_usage_with_departments

def identify_dept_budget_status():
    """
    Identify if each department is over or under budget based on the total data usage of its users. Print the department name, total data usage in bytes, and whether it is over or under budget.
    """
    # Load the data
    usage_with_dept = load_usage_with_departments()
    budgets_df = read_datafile("budgets")

    # Group by department and sum the filesize to get total data usage per department
    dept_usage = (
        usage_with_dept
        .groupby("dept", as_index=False)["filesize"]
        .sum()
        .rename(columns={"filesize": "total_filesize"})
    )

    # Merge with budgets to get the budget for each department
    dept_usage = dept_usage.merge(budgets_df, on="dept", how="left")

    # Determine if each department is over or under budget
    dept_usage["budget_status"] = dept_usage.apply(
        lambda row: "over budget" if row["total_filesize"] > row["budget"] else "under budget",
        axis=1
    )

    # Print the results
    for _, row in dept_usage.iterrows():
        print(f"Department: {row['dept']}, Total Data Usage: {row['total_filesize']} bytes, Budget Status: {row['budget_status']}")

if __name__ == "__main__":
    identify_dept_budget_status()