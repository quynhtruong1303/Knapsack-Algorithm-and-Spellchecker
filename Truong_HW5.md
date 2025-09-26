# Homework 4

**Name**: Nha Truong

**Student ID**: 10070780

**Due**: Nov 26, 2024

## Q1 -  Case Scenario
### a) Depth-First Search - Postorder traversal: left -> right -> root
This ensures that the dependent nodes (children nodes) have been processed, meaning a server can only be patched if all the servers it depends on are patched. 
### b) Pseudocode
```
Input: Directed graph G = (V, E) where V = servers and E = connections
Output: Safe sequence of servers for patching

1. Initialize:
   - visited = Set() to track visited servers
   - patch_sequence = List() to store the safe patching order

2. Define function dfs(node):
   - If node is already in visited, return.
   - Mark node as visited.
   - For each child in the adjacency list of node:
      - Call dfs(child) recursively.
   - Append node to patch_sequence (postorder traversal).

3. For each server in the graph:
   - If the server is not visited, call dfs(server).

4. Reverse patch_sequence (postorder traversal yields bottom-up order).

5. Return patch_sequence.
```
### c) Challenges
- Potentially stuck in infinite loop due to a server being indirectly or directly dependent on itself. Possile solution could be creating another list called 'patch-in-progress' to track servers that are in the process of patching if it is ever revisited. 
- Deep recursions for large graphs can lead to stack overflow, thus, an iterative approach can be implemented

### d) Pseudocode for Halting Traversal
```
1. Define function dfs_with_halt(node):
   - If node is already visited, return False.
   - If node is in target_servers and already patched, return True.
   - Mark node as visited.
   - For each child in the adjacency list of node:
      - If dfs_with_halt(child) returns True, propagate the halt signal.
   - Return False (no target servers found in this path).

2. For each server in the graph:
   - If dfs_with_halt(server) returns True, halt the traversal and return True.

3. If no halts occur, return False.
```

**Challenges**
- Halting the traversal prematurely as soon as a target server is patched could lead to cutting of critical servers, especially if the target servers are interdependent. A solution could be to halt only if all target servers that need to be patched have been processed. 

### e) Load-Based Patching
```
1. Initialize:
   - visited = Set() to track visited servers
   - skipped = Set() to track skipped servers due to high load
   - patch_sequence = List() to store the patching order

2. Define function dfs_with_load(node):
   - If node is already in visited, return.
   - If node’s load > load_threshold:
      - Add node to skipped and return.
   - Mark node as visited.
   - For each child in the adjacency list of node:
      - Call dfs_with_load(child) recursively.
   - Append node to patch_sequence.

3. For each server in the graph:
   - If the server is not visited, call dfs_with_load(server).

4. Retry skipped servers:
   - While skipped is not empty:
      - For each server in skipped:
         - If server’s load <= load_threshold:
            - Remove from skipped and call dfs_with_load(server).

5. Return patch_sequence.
```

**Challenges**
- If certain servers never drops beow threshold, the algorithm will retry indefinitely.
    - Solution: add maximum retry limit
- A skipped server may delay patching for dependent servers

## Q2 - Knapsack Problem
### Part 1 - Dynamic Programming Approach
**Output**
- Selected Packages: 6, 10, 14, 15, 16
- Total Weight: 50 kg
- Total Value: $311

### Part 2 - Greedy Approach 
The Greedy Knapsack Algorithm approximates the optimal solution to the knapsack problem by selecting items based on their value-to-weight ratio. It prioritizes items with the highest ratio and adds them to the knapsack until the capacity is reached.
- Step 1: Calculate the value-to-weight ratio for each item.
- Step 2: Sort items in descending order of their ratio.
- Step 3: Iteratively add items to the knapsack, starting with the highest ratio, ensuring that the total weight does not exceed the knapsack’s capacity.
- Step 4: Once the knapsack is full or all items have been considered, return the list of selected items along with their total weight and value.

**Output**
- Selected Packages: 1, 8, 10, 15, 16, 18
- Total Weight: 50 kg
- Total Value: $307

### Comparison Analysis
- DP is ideal for optimal results but is slower and uses more memory.
- Greedy is faster and more memory-efficient but may not always give the best result, as observed in the output total values. 

## Q3 - 'Toy' Spelling Checker using Levenshtein Edit Distance (LED) algorithm
**Output with maximum 7 suggestions**

Dictionary size: 29056

- Suggestions for 'homan': {'woman': (1, 323), 'human': (1, 170), 'coman': (1, 17), 'roman': (1, 8), 'man': (2, 1648), 'women': (2, 385), 'home': (2, 294)}
- Suggestions for 'spote': {'spoke': (1, 218), 'spite': (1, 117), 'spot': (1, 76), 'spots': (1, 12), 'smote': (1, 4), 'spore': (1, 3), 'some': (2, 1536)}
- Suggestions for 'belst': {'best': (1, 268), 'beast': (1, 26), 'belt': (1, 11), 'felt': (2, 697), 'west': (2, 280), 'rest': (2, 206), 'else': (2, 201)}

...

- Suggestions for 'odoor': {'door': (1, 498), 'odour': (1, 19), 'odor': (1, 6), 'poor': (2, 128), 'floor': (2, 105), 'doors': (2, 47), 'doom': (2, 6)}
- Suggestions for 'colone': {'colonel': (1, 143), 'colony': (1, 57), 'colon': (1, 9), 'cologne': (1, 3), 'alone': (2, 337), 'close': (2, 219), 'colonies': (2, 202)}

## Extra Credits
### Algorithm to represent $269.63
- Input: Given an amount ($269.63), break it into dollars and cents.
- Denominations: Use predefined denominations (e.g., $100, $50, $1, 50¢, 25¢, etc.).
- Greedy Approach: Start with the largest denomination and subtract as many of that - denomination as possible without exceeding the remaining amount.
- Repeat: Move to the next smaller denomination and repeat until the entire amount is broken down.
- Output: Return the minimal number of bills and coins required to make the amount.

**Final Change**
- Bills: 2 × $100, 1 × $50, 1 × $10, 1 × $5, 4 × $1
- Coins: 1 × 50¢, 1 × 10¢, 3 × 1¢

### Output for $517.89
100$: 5 

10$: 1

5$: 1

1$: 2

50¢: 1

25¢: 1

10¢: 1

1¢: 4



