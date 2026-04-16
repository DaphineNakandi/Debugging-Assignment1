def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
        if record_id % 2 != 0:
            record_ids.remove(record_id)
    return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
Scleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]

# modifying the original list
def clean_database(record_ids):
    # Iterate backwards to safely remove
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.remove(record_ids[i])
    return record_ids

# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")  # EXPECTED: [4, 6, 10]


#creating a new list
def clean_database(record_ids):
    # Create a new list with only even numbers
    return [record_id for record_id in record_ids if record_id % 2 == 0]

# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")  # EXPECTED: [4, 6, 10]
