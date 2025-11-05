# Solution for Pizza Challenge 2025

# Get instructions from input
with open("./input.txt", "r") as f:
	input_content = f.read().strip()
	instructions = list(input_content)


# Part 1

# Current position of Maria
x, y = (0, 0)

# Initialize the delivery set
deliveries = set()

# Deliver the initial pizza
deliveries.add((x, y))

# Iterate through the instructions and deliver the pizzas
for instruction in instructions:
	if instruction == '^': y += 1
	elif instruction == 'v': y -= 1
	elif instruction == '>': x += 1
	elif instruction == '<': x -= 1

	# Add the current position to the deliveries set
	deliveries.add((x, y))

print("[Part One]: No. of houses with at least one pizza:", len(deliveries))


# Part 2

# Current position for Maria and Clovis
maria, clovis = (0, 0), (0, 0)

# Initialize the delivery counter
deliveries = set()

# Make the initial delivery of pizza
deliveries.add((0, 0))

for i, inst in enumerate(instructions):
	# The even move is for Maria and the odd move is for Clovis
	x, y = maria if i % 2 == 0 else clovis

	if inst == '^': y += 1
	elif inst == 'v': y -= 1
	elif inst == '>': x += 1
	elif inst == '<': x -= 1

	deliveries.add((x, y))

	if i % 2 == 0: maria = (x, y)
	else: clovis = (x, y)

print("[Part Two]: No. of houses with at least one pizza:", len(deliveries))
