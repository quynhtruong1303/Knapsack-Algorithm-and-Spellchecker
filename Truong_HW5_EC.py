def make_change(amount):
    # List of denominations from largest to smallest
    denominations = [
        (100, "100$"), (50, "50$"), (20, "20$"), (10, "10$"), (5, "5$"), (1, "1$"),
        (0.5, "50¢"), (0.25, "25¢"), (0.1, "10¢"), (0.05, "5¢"), (0.01, "1¢")
    ]
    
    # Dictionary to hold the number of each denomination
    change = {}
    
    # Go through each denomination from largest to smallest
    for value, name in denominations:
        # Find how many of this denomination we can use
        count = int(amount // value)
        if count > 0:
            # Store the result in the change dictionary
            change[name] = count
            # Subtract the value of the coins/bills used
            amount = round(amount - count * value, 2)
    return change

if __name__ == "__main__":
    # Example usage
    amount = float(input("Enter dollar amount: "))
    change = make_change(amount)
    # Display the result
    print(f"Change for ${amount}:")
    for denom, count in change.items():
        print(f"{denom}: {count}")
