from dotenv import load_dotenv
import aocd

load_dotenv()

data = aocd.get_data(day=2,year=2026)
# data = "roygbvroygbvroygbv"
data = 'r' + data
data_lst = list(data)
# data_lst = list('roygbv')
reference = "roygbv"
ref_lst = list(reference)

def calc_dist(data_lst):
    distances = {}
    for x in ref_lst:
        for y in ref_lst:
            dist = ref_lst.index(y)-ref_lst.index(x)
            if dist <= 0:
                dist += 6
            distances[(x,y)] = dist

    total_dist = 0

    for idx, c2 in enumerate(data_lst):
        if idx == 0:
            continue
        c1 = data_lst[idx-1]
        total_dist += distances[(c1,c2)]

    print(total_dist)

calc_dist(data_lst)



new_lst = sorted(data_lst,key= lambda x: list('rvbgyo').index(x) )
print(new_lst)
calc_dist(new_lst)