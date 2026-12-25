"""Left action of the block subgroup on its slots, for deg3.cpp. usage: deg3_table.py 8|16"""
import sys, support_check as S
H = S.Q if sys.argv[1] == '8' else sorted(S.N)
pos = {x: i for i, x in enumerate(H)}
print(len(H), len(H)); [print(*[pos[S.mul(k, x)] for x in H]) for k in H]
