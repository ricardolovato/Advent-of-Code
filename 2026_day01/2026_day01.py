
input_file = 'test_input.txt'
input_file = 'input.txt'

with open(input_file) as f_in:
    lines = f_in.readlines()
id_list = [int(line) for line in lines]

common_ids = {current_id:0 for current_id in id_list}
for current_id in id_list:
    common_ids[current_id] += 1

top_ids = list(common_ids.keys())[0:3]
for current_id, count in common_ids.items():
    if current_id in top_ids: continue        

    # Find out if the current id is greater than any of the top ids 
    if any(common_ids[current_id] > common_ids[top_ids[idx]] for idx in range(3)):
        current_counts = [common_ids[curr] for curr in top_ids]

        # Replace the lowest item in the list 
        lowest_idx = min(range(len(current_counts)), key=current_counts.__getitem__)

        top_ids[lowest_idx] = current_id

# P2
bottom_ids = list(common_ids.keys())[0:3]
for current_id, count in common_ids.items():
    if current_id in bottom_ids: continue
    # Find out if the current id is greater than any of the top ids 
    if any(common_ids[current_id] < common_ids[bottom_ids[idx]] for idx in range(3)):
        current_counts = [common_ids[curr] for curr in bottom_ids]

        # Replace the lowest item in the list 
        lowest_idx = max(range(len(current_counts)), key=current_counts.__getitem__)

        bottom_ids[lowest_idx] = current_id


print(top_ids[0] * top_ids[1] * top_ids[2])
print(bottom_ids[0] * bottom_ids[1] * bottom_ids[2])