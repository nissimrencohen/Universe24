"""Write soup_q_tab.h: group table, quartet channels c h^k, face directions. usage: soup_q_tab.py"""
import gates as G
M = G.M; TAB = G.TAB
rows = lambda a: ','.join('{' + ','.join(map(str, r)) + '}' for r in a)
open('soup_q_tab.h', 'w').write(
    f'static const int MUL[48][48]={{{rows([[TAB[a][b] for b in range(48)] for a in range(48)])}}};\n'
    f'static const int INV[48]={{{",".join(str(M.G.inverses[a]) for a in range(48))}}};\n'
    f'static const int POW[48][4]={{{rows([[TAB[c][p] for p in G.POW] for c in range(48)])}}};\n'
    f'static const int FR[48][3]={{{rows([G.F[c] for c in range(48)])}}};\n')
print('installed q', M.ONSITE)
