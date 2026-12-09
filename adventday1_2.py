from aocd import get_data
from dotenv import load_dotenv
import math

load_dotenv()

data = get_data(day=1,year=2026)
data_lst = data.split('\n')
data_lst = [int(i) for i in data_lst]

freq_dict = {}
# top_freqs = [(1,math.inf),(2,math.inf),(3,math.inf)]
for id in data_lst:
    if id in freq_dict.keys():
        freq_dict[id] += 1
    else:
        freq_dict[id] = 1

# for id, f in freq_dict.items():
#      for idx, (num, freq) in enumerate(top_freqs):
#         if f == 2:
#             print(id,f)
#             print(top_freqs)
#         if freq_dict[id] < freq:
#             top_freqs[idx] = (id,freq_dict[id])
#             break

lst = list(freq_dict.items())
lst.sort(key = lambda x: x[1])
top_freqs = lst[:3]

answer = top_freqs[0][0]*top_freqs[1][0]*top_freqs[2][0]

print(answer)