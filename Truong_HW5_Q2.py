#################################################
# Description: Homework 5 - Q2
#              Part 1: Computes the optimal solution by 
#                 building a DP table to maximize the value 
#                 of selected items within the weight capacity.
#              Part 2: Approximates the solution by selecting
#                 items based on their value-to-weight ratio 
#                 until the capacity is reached.
# Name: Nha Truong
# Due: Nov 26, 2024
#################################################

def knapsack_dp(weights, values, capacity):
    '''
    Calculates the maximum value that can be obtained by selecting a subset of items 
    such that the total weight does not exceed the knapsack's capacity.

    Parameters
    ----------
    weights (list of int): The weights of the items.
    values (list of int): The values of the items.
    capacity (int): The capacity of the knapsack.

    Returns
    -------
    tuple:
        - selected_packages (list of int): Indices of the selected items (1-based).
        - total_weight (int): Total weight of the selected items.
        - total_value (int): Total value of the selected items.
    '''
    n = len(weights)        # number of packages
    # Initialize DP table 21x51
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    # Populate DP table
    for i in range(1, n + 1):
        for w in range(capacity + 1):   # iterates over each possible weight capacity
            if weights[i - 1] <= w:     # if current package's weight <= current capacity
                # take value from previous row OR add current package's value and the best value achievable with remaining capacity
                dp[i][w] = max(dp[i - 1][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            else:           # else, keep value from previous row
                dp[i][w] = dp[i - 1][w]
    
    # Backtrack to find selected packages
    selected_packages = []
    total_weight = 0
    total_value = dp[n][capacity]   # maximum knapsack value 
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_packages.append(i)  # add package (1-based index)
            total_weight += weights[i - 1]
            w -= weights[i - 1]

    selected_packages.reverse()  # Reverse for proper order
    return selected_packages, total_weight, total_value


def knapsack_greedy(weights, values, capacity):
    '''
    Greedy approach to approximates the solution to the knapsack problem by selecting items 
    with the highest value-to-weight ratio first, until the knapsack reaches its capacity. 

    Parameters
    ----------
    weights (list of int): The weights of the items.
    values (list of int): The values of the items.
    capacity (int): The capacity of the knapsack.

    Returns
    -------
    tuple: A tuple containing:
        - selected_packages (list of int): Indices of the selected items (1-based).
        - total_weight (int): Total weight of the selected items.
        - total_value (int): Total value of the selected items.
    '''
    # Calculate value-weight ratios
    # tuple includes (ratio, weight, value, package_id)
    packages = [(values[i] / weights[i], weights[i], values[i], i + 1) for i in range(len(weights))]
    packages.sort(reverse=True, key=lambda x: x[0])  # Sort by ratio in descending order

    total_weight = 0
    total_value = 0
    selected_packages = []

    # load packages with the highest ratios until knapsack is full
    for ratio, weight, value, package_id in packages:
        if total_weight + weight <= capacity:
            selected_packages.append(package_id)
            total_weight += weight
            total_value += value

    return selected_packages, total_weight, total_value

if __name__ == "__main__":
    weights = [9, 15, 25, 7, 8, 8, 7, 1, 4, 12, 14, 9, 7, 6, 11, 13, 20, 4, 5, 10]
    values = [54, 90, 120, 42, 44, 48, 35, 1, 20, 75, 80, 50, 38, 33, 70, 85, 110, 22, 26, 58]
    capacity = 50

    # Results using DP approach
    selected, total_weight, total_value = knapsack_dp(weights, values, capacity)
    print("Selected Packages:", selected)
    print("Total Weight:", total_weight, "kg")
    print(f"Total Value: ${total_value:.2f}\n")

    # Results using greedy approach
    selected_greedy, total_weight_greedy, total_value_greedy = knapsack_greedy(weights, values, capacity)
    print("Selected Packages (Greedy):", selected_greedy)
    print("Total Weight (Greedy):", total_weight_greedy, "kg")
    print(f"Total Value (Greedy): ${total_value_greedy:.2f}\n")