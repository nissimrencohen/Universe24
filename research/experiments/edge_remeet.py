"""Kinematics: from which 2-carrier edge words do free carriers ever share an edge again (no rule needed)?"""
import itertools, collections, edge as E

I = type('I', (dict,), {'__missing__': lambda s, w: w})()
tally, last = collections.Counter(), 0
for a in range(3):
    for c in itertools.combinations(E.EDGE[a], 2):
        cur, hit = E.place(E.word(c)), None
        for t in range(1, 601):
            cur, _ = E.update(cur, I)
            keys = {(x + E.LOW[g][0], y + E.LOW[g][1], z + E.LOW[g][2], E.AXIS[g]) for x, y, z, g in cur}
            if len(keys) == 1:
                hit = t; last = max(last, t)
                break
        equal = E.MOM[c[0]] == E.MOM[c[1]]
        tally['equal_labels' if equal else 'unequal_labels', 'meets_again' if hit else 'never'] += 1
print(dict(tally), 'latest_first_remeet_tick', last)
