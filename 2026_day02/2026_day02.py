
def count_distance(pgm):
    positions = 'roygbv'
    distance = 0
    current_position = 0
    for next_position in pgm:
        idx = current_position + 1

        while positions[idx] != next_position:
            idx += 1
            if idx >= len(positions) - 2:
                positions += 'roygbvroygbv'

        current_distance = idx - current_position
        distance += current_distance

        # print(f'{next_position} -> {idx}: {current_distance}')
        # print(positions)
        current_position = idx
        # print(' '*current_position + '^')
    # print()
    return distance

with open ('2026_day02/input.txt') as f_in:
    pgm = f_in.readline().strip()

distance = count_distance(pgm)
print(f'distance: {distance}')

# Part 2
# don't test combinations, just create a new program counter with colors in order
colors = ['r', 'v', 'b', 'g', 'y', 'o']
counts = [len([c for c in pgm if c == color]) for color in colors]
pgm = ''.join([color * count for color, count in zip(colors, counts)])

distance = count_distance(pgm)
print(f'distance: {distance}')