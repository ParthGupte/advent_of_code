from aocd import get_data
from dotenv import load_dotenv

load_dotenv()

data = get_data(day=1,year=2026)
data_lst = data.split('\n')
data_lst = [int(i) for i in data_lst]

freq_dict = {}
top_freqs = [(1,0),(2,0),(3,0)]
for id in data_lst:
    if id in freq_dict.keys():
        freq_dict[id] += 1
    else:
        freq_dict[id] = 1

for id, f in freq_dict.items():
     for idx, (num, freq) in enumerate(top_freqs):
        if freq_dict[id] > freq:
            top_freqs[idx] = (id,freq_dict[id])
            break


answer = top_freqs[0][0]*top_freqs[1][0]*top_freqs[2][0]

print(answer)

