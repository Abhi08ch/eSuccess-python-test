#Q5 -> Group Anagrams
from collections import defaultdict

def grp_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())

strs = ["eat", "tea", "tan", "ate", "nat", "bat"] 
print(grp_anagrams(strs))