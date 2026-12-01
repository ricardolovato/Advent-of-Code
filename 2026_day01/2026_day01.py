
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

    for idx in range(3):
        if common_ids[current_id] > common_ids[top_ids[idx]]:
            top_ids[idx] = current_id
            break

print(top_ids[0] * top_ids[1] * top_ids[2])

# 214212750 too high
# 129518750 correct 

# p2 284756420