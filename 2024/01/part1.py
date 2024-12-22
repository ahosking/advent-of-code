

def read_input_file():
    left_column = []
    right_column = []

    with open('input.txt', 'r') as file:
        for line in file:
            # Split the line into two numbers
            numbers = line.strip().split()

            # Ensure there are exactly two numbers per line
            if len(numbers) != 2:
                print(f"Warning: Line '{
                      line.strip()}' does not contain exactly two numbers. Skipping.")
                continue

            # Convert strings to integers and append to respective arrays
            left_column.append(int(numbers[0]))
            right_column.append(int(numbers[1]))

    return left_column, right_column


# Read the input file and get the two columns
left_array, right_array = read_input_file()

# Sort both arrays from smallest to largest
left_array.sort()
right_array.sort()

# try using zip to do the math between items
difference_array = [abs(right - left) for right,
                    left in zip(right_array, left_array)]

total_distance = sum(difference_array)

# Print the results (for verification)
print("Left column:", left_array)
print("Right column:", right_array)
print("Difference array:", difference_array)
print("Total distance:", total_distance)
print()
print()
print("Your final answer is:", total_distance)
