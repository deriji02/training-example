from src.utils import load_usage_with_departments, read_datafile

def identify_user_spend_descending():
    """
    Identify the total spend for each user based on their data usage and the cost per unit for each file type. Print the users in descending order of their total spend, along with the total spend amount.
    """
    usage_with_dept = load_usage_with_departments()

    # Load costs and merge to get cost_per_unit
    costs_df = read_datafile("costs")

    usage_with_costs = usage_with_dept.merge(costs_df, on="filetype", how="left")

    # Calculate spend for each file
    usage_with_costs["spend"] = (
        usage_with_costs["filesize"] * usage_with_costs["cost_per_unit"]
    )

    # Sum spend for each user
    user_spend = (
        usage_with_costs
        .groupby(["user_id", "username"], as_index=False)["spend"]
        .sum()
    )

    # Sort users by spend in descending order
    user_spend_sorted = user_spend.sort_values(by="spend", ascending=False)

    # Print the users and their total spend
    for _, row in user_spend_sorted.iterrows():
        print(f"User: {row['username']}, Total Spend: {row['spend']}")

if __name__ == "__main__":
    identify_user_spend_descending()
