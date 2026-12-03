import os

# The dial starts by pointing at 50.
WHEEL_POSITION = 50
PASSWORD = 0
ROTATIONS = []


def read_input_file():
    # Get the directory of the current running file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(current_dir, "../input.txt")

    with open(input_path, "r", encoding="utf-8") as file:
        for line in file:
            # Process each line to get the direction and the number of steps
            dir_char = line[0]
            steps = int(line[1:])
            ROTATIONS.append((dir_char, steps))


def rotate_wheel(direction, steps, current_position):
    # Implement the logic to rotate the wheel based on direction and steps
    # wheel goes from 0 to 99 and wraps around
    if direction.lower() == "r":
        new_position = (current_position + steps) % 100
    elif direction.lower() == "l":
        new_position = (current_position - steps) % 100
    else:
        raise ValueError("Invalid direction. Use 'l' or 'r'.")

    print(
        f"Rotating {direction} by {steps} steps from {current_position} to \
              {new_position}"
    )
    if new_position == 0:
        global PASSWORD
        PASSWORD += 1
        print(f"The dial points at 0! Incrementing password to {PASSWORD}")

    return new_position


# Read the input file and process rotations
read_input_file()
for direction, steps in ROTATIONS:
    WHEEL_POSITION = rotate_wheel(direction, steps, WHEEL_POSITION)
print(f"The final password is: {PASSWORD}")
