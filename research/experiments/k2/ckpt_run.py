"""Checkpointing wrapper around the frozen e57_floor_release.py (no frozen code modified).

Usage: same env as e57, `python k2/ckpt_run.py <J> <sgn>` from research/experiments.
- Records the last retract() output and, on every accepted iteration logged by e32.run, writes
  runs/E26_tnodes/ckpt/ck_<J><sgn><SUFFIX>.json = {'p', 'it', 'c', 'orig_start'} atomically.
- If CKPT_RESUME=1 and that checkpoint exists, N36_START is replaced by it (a restart from the last
  accepted iterate after a container restart). The summary's start_file then names the checkpoint.
"""
import os, sys, json, runpy
EXP = '/home/user/Universe24/research/experiments'
sys.path.insert(0, EXP); os.chdir(EXP)
import e32_n8_family as N8
CK = N8.OUT / 'ckpt'; CK.mkdir(exist_ok=True)
TAG = f"{sys.argv[1]}{sys.argv[2]}{os.environ['N36_SUFFIX']}"
CKF = CK / f'ck_{TAG}.json'
ORIG = os.environ.get('N36_START', '')
if os.environ.get('CKPT_RESUME') == '1' and CKF.exists():
    ORIG = json.loads(CKF.read_text()).get('orig_start', ORIG)
    os.environ['N36_START'] = f'ckpt/ck_{TAG}.json'
    print('CKPT resume from', os.environ['N36_START'], 'it', json.loads(CKF.read_text())['it'], flush=True)
_last = {}
_retract = N8.retract
def retract(q):
    out = _retract(q); _last['p'] = out[0]; return out
N8.retract = retract
_log = N8.log
def log(*a):
    _log(*a)
    if len(a) >= 3 and a[0] == 'N8' and isinstance(a[2], dict) and a[2].get('accepted') and 'p' in _last:
        tmp = CK / f'ck_{TAG}.json.tmp'
        tmp.write_text(json.dumps({'p': [float(x) for x in _last['p']], 'it': a[2]['it'], 'c': a[2]['c'], 'orig_start': ORIG}))
        os.replace(tmp, CKF)
N8.log = log
sys.argv = ['e57_floor_release.py'] + sys.argv[1:3]
runpy.run_path(os.path.join(EXP, 'e57_floor_release.py'), run_name='__main__')
