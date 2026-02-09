from src.utils import load_usage_with_departments, read_datafile

def identify_user_with_highest_pdf_spend():
    """
    Identify the user who has spent the most storing PDF files.
    """

    # Load merged usage + user + department data
    usage_with_dept = load_usage_with_departments()

    # Filter for .pdf files
    pdf_files = usage_with_dept[usage_with_dept["filetype"] == ".pdf"]

    if pdf_files.empty:
        print("No .pdf files found in the dataset.")
        return

    # Load costs and merge to get cost_per_unit
    costs_df = read_datafile("costs")

   # print(costs_df.columns.tolist())  # Debugging: Check the columns in costs_df

    pdf_with_costs = pdf_files.merge(costs_df, on="filetype", how="left")

    # Calculate spend for each .pdf file
    pdf_with_costs["spend"] = (
        pdf_with_costs["filesize"] * pdf_with_costs["cost_per_unit"]
    )

    # Sum spend for each user
    user_spend = (
        pdf_with_costs
        .groupby(["user_id", "username"], as_index=False)["spend"]
        .sum()
    )

    # Find the user with the highest total PDF spend
    top_user_row = user_spend.loc[user_spend["spend"].idxmax()]
    top_user = top_user_row["username"]
    top_spend = top_user_row["spend"]

    print(
        f"The user who has spent the most storing .pdf files is {top_user} "
        f"with a total spend of {top_spend}."
    )

if __name__ == "__main__":
    identify_user_with_highest_pdf_spend()
