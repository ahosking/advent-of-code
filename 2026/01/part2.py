from pathlib import Path

input_path = Path(__file__).parent / "input.txt"
# open input.txt and get the most commonly seen ids in the text file


def read_input_file(top_vals=3):

    with open(input_path, 'r', encoding='utf-8') as file:
        # Read all lines from the file
        lines = file.readlines()

        # Create a dictionary to count occurrences of each ID
        id_count = {}

        for line in lines:
            # Split the line into IDs (assuming they are space-separated)
            ids = line.strip().split()

            for id in ids:
                if id in id_count:
                    id_count[id] += 1
                else:
                    id_count[id] = 1

    # Sort the IDs by their counts in descending order and return the top N
    # sorted_ids = sorted(id_count.items(), key=lambda x: x[1], reverse=True)
    # return sorted_ids[:top_vals]
    # Sort the IDS by their counts in ascending order and return the top N
    sorted_ids = sorted(id_count.items(), key=lambda x: x[1], reverse=False)
    return sorted_ids[:top_vals]


top_ids = read_input_file(3)
id_product = 0
print("Least commonly seen IDs:")
for id, count in top_ids:
    print(f"ID: {id}, Count: {count}")
    if id_product == 0:
        id_product = int(id)
    else:
        id_product *= int(id)

print(f"Product of the least commonly seen IDs: {id_product}")
