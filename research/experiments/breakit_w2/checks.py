from common import *
import p1_composite as P, p1_search as S, p1w2_refine as R
print('NV entries set', sorted(set(map(tuple, NV.astype(int).tolist()))))
print('NV all +-e_i', np.all(np.abs(NV).sum(1) == 1) and np.all(np.abs(NV).max(1) == 1))
print('NPRIME all +-e_i', np.all(np.abs(P.NPRIME).sum(1) == 1))
coins = R.coin_list()
print('coin_list first 5 idx', [(c['idx'], c['sig'], round(c['win96'], 5)) for c in coins[:5]], 'n coins', len(coins))
print('n entries with win_cert', sum(1 for r in CERT if r.get('win_cert') is not None))
# duplicates by y?
ys = {}
for i, r in enumerate(CERT):
    if r.get('win_cert') is not None:
        ys.setdefault(tuple(np.round(r['y'], 8)), []).append(i)
print('distinct y among certified', len(ys))
wins = {}
for i, r in enumerate(CERT):
    if r.get('win_cert') is not None:
        wins.setdefault((r['sig'], round(r['win_cert'], 9)), []).append(i)
print('win collision groups with distinct y:', [(k, v) for k, v in wins.items() if len({tuple(np.round(CERT[i]['y'], 8)) for i in v}) > 1])
for ci in range(5):
    e = CERT[coins[ci]['idx']]
    C = my_coin(e); C2 = S.coin_sig(e['h'], np.array(e['y']), e['sig'])
    k = np.random.default_rng(ci).uniform(0, TWO_PI, (200, 3))
    Um = myU(k, C)
    inv = np.abs(np.einsum('ab,mbc->mac', LZ, Um) - np.einsum('mab,bc->mac', Um, LZ)).max()
    uni = np.abs(C @ C.conj().T - np.eye(48)).max()
    eq = np.abs(C - C2).max()
    eqU = np.abs(Um - P.U_of_k(k, C2)).max()
    # U(k+R) = -U(k)
    anti = np.abs(myU(k + np.pi, C) + Um).max()
    # sector basis spans same space as P.SECT
    sp = np.abs(BS['s'] @ BS['s'].conj().T - P.SECT['s'] @ P.SECT['s'].conj().T).max()
    print(ci, 'idx', coins[ci]['idx'], 'h', e['h'], 'unit', f'{uni:.1e}', 'LZ-inv', f'{inv:.1e}', 'C=coin_sig', f'{eq:.1e}', 'U=U_of_k', f'{eqU:.1e}',
          'U(k+R)=-U', f'{anti:.1e}', 'sector proj same', f'{sp:.1e}', 'v_rms_s', round(e['v_rms_s'], 4), 'cone_s', round(e['cone_s'], 4), 'W96', e['W_cert'])
