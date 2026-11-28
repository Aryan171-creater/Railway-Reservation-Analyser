import os
import pandas as pd
import matplotlib.pyplot as plt


def load_and_clean_data(filename):
    """Loads the CSV file, validates fares, and skips invalid rows."""
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found.")
        return None

    try:
        df = pd.read_csv(filename)
    except Exception as e:
        print(f"Error reading file '{filename}': {e}")
        return None

    valid_rows = []
    for _, row in df.iterrows():
        pnr = row.get("PNR", "Unknown")
        fare = row.get("Fare")
        try:
            # Attempt to convert fare to a valid positive number
            numeric_fare = float(fare)
            if pd.isna(numeric_fare) or numeric_fare < 0:
                raise ValueError("Invalid fare value")
            row_copy = row.copy()
            row_copy["Fare"] = numeric_fare
            valid_rows.append(row_copy)
        except (ValueError, TypeError):
            print(f"Warning: Row with PNR {pnr} skipped - invalid fare.")

    cleaned_df = pd.DataFrame(valid_rows)
    print(f"Valid records analysed: {len(cleaned_df)}")
    return cleaned_df


def show_bookings_per_train(df):
    """Groups data by train to count total bookings and displays a bar chart."""
    if df.empty:
        print("No valid records to display.")
        return

    # Count bookings per train sorted descending to match expected test output
    bookings = df.groupby("Train").size().sort_values(ascending=False)

    print()
    for train, count in bookings.items():
        print(f"{train} : {count}")
    print(f"Total bookings: {len(df)}")

    # Plot bar chart
    plt.figure(figsize=(8, 5))
    bookings.plot(kind="bar", color=["#2b5c8f", "#4a90e2", "#7bb3f0"], edgecolor="black")
    plt.title("Total Bookings per Train")
    plt.xlabel("Train")
    plt.ylabel("Number of Bookings")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def show_revenue_per_train(df):
    """Calculates revenue per train for Confirmed tickets only and plots a bar chart."""
    if df.empty:
        print("No valid records to display.")
        return

    confirmed_df = df[df["Status"].str.strip().str.lower() == "confirmed"]

    if confirmed_df.empty:
        print("\nNo confirmed bookings found.")
        print("Total confirmed revenue: Rs. 0")
        return

    # Sum fares for confirmed bookings per train sorted descending
    revenue = confirmed_df.groupby("Train")["Fare"].sum().sort_values(ascending=False)

    print()
    for train, rev in revenue.items():
        # Format as integer if whole number, else 2 decimal places
        formatted_rev = int(rev) if rev.is_integer() else round(rev, 2)
        print(f"{train} : Rs. {formatted_rev}")

    total_rev = revenue.sum()
    formatted_total = int(total_rev) if total_rev.is_integer() else round(total_rev, 2)
    print(f"Total confirmed revenue: Rs. {formatted_total}")

    # Plot bar chart
    plt.figure(figsize=(8, 5))
    revenue.plot(kind="bar", color=["#2e7d32", "#4caf50", "#81c784"], edgecolor="black")
    plt.title("Confirmed Revenue per Train (Rs.)")
    plt.xlabel("Train")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def show_status_summary(df):
    """Groups data by Status to count Confirmed, Waiting, and Cancelled tickets."""
    if df.empty:
        print("No valid records to display.")
        return

    status_counts = df.groupby("Status").size()
    print("\nTicket Status Summary:")
    for status in ["Confirmed", "Waiting", "Cancelled"]:
        count = status_counts.get(status, 0)
        print(f"{status} : {count}")


def main():
    print("=== Railway Reservation Analyzer ===")
    filename = input("Enter CSV filename (press Enter for 'bookings.csv'): ").strip()
    if not filename:
        filename = "bookings.csv"

    df = load_and_clean_data(filename)
    if df is None:
        return

    while True:
        print("\n--- Menu ---")
        print("1. Bookings per train")
        print("2. Revenue per train (Confirmed only)")
        print("3. Ticket status summary (Confirmed / Waiting / Cancelled)")
        print("4. Exit")

        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            show_bookings_per_train(df)
        elif choice == "2":
            show_revenue_per_train(df)
        elif choice == "3":
            show_status_summary(df)
        elif choice == "4":
            print("Exiting Railway Reservation Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
