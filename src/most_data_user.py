from src.utils import read_datafile


def find_user_with_most_data_usage():
    """
    Identify the user with the highest total data usage and print their name and total data usage in bytes.
    """

    # Load the data
    usage_df = read_datafile("usage")
    users_df = read_datafile("users")

    #Group usage data by user_id and sum the filesize
    totals = (
        usage_df
        .groupby("user_id", as_index=False)["filesize"]
        .sum()
        .rename(columns={"filesize": "total_filesize"})
    )

    # Identify ID of the user with the highest total_filesize
    top_user_id = totals.loc[totals["total_filesize"].idxmax(), "user_id"]     

    # Look up the corresponding user name in the users DataFrame
    top_user_name = users_df.loc[users_df["user_id"] == top_user_id, "username"].iloc[0]

    # Look up the total_filesize
    top_user_filesize = totals.loc[totals["user_id"] == top_user_id, "total_filesize"].iloc[0]

    print(f"The user with the most data usage is {top_user_name} " 
          f"with a total of {top_user_filesize} bytes of data stored."
    )

if __name__ == "__main__":
    find_user_with_most_data_usage()