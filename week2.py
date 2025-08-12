# Step 1: Create an empty list
my_list = []

# Step 2: Append elements in one go
for item in [10, 20, 30, 40]:
    my_list.append(item)

# Step 3: Insert 15 at index 1
my_list.insert(1, 15)

# Step 4: Extend with another list
my_list += [50, 60, 70]

# Step 5: Remove last element
my_list.pop()

# Step 6: Sort the list
my_list.sort()

# Step 7: Print final list and index of 30
print("Final list:", my_list)
print("Index of 30:", my_list.index(30))
