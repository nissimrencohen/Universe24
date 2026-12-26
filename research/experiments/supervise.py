"""Shared supervisor for every long run. The parent owns the wall limit, writes a heartbeat, and stops on abnormal crashing.
A child prints 'T n ...' before item n and 'R n tag' after it; it is restarted past the item that killed or stalled it.
Waiter (run it as its own background task): supervise.py watch LOG CAP_SECONDS"""
import sys, os, time, collections, subprocess

def supervise(argv, out, procs, seconds, stall=300, beat=300, floor=20, rate=0.003):
    """argv(seed, seconds_left, skip) -> child command. Exit status 0 = ran to the end, 1 = stopped early."""
    os.makedirs(out); t0 = time.time(); end = t0+seconds; n = collections.Counter(); run = {}; row = collections.Counter()
    path = lambda s: f'{out}/seed_{s}.log'
    pos = collections.Counter(); last = {}; reason = None; next_beat = t0
    def read(s):
        """new complete lines of one seed log."""
        with open(path(s), 'rb') as f:
            f.seek(pos[s]); b = f.read()
        b = b[:b.rfind(b'\n')+1]; pos[s] += len(b)
        for l in b.decode(errors='replace').splitlines():
            w = l.split()
            if len(w) > 1 and w[0] == 'T': last[s] = int(w[1])
            if len(w) == 3 and w[0] == 'R': n[w[2]] += 1; n['sets'] += 1; row[s] = 0
    def start(s):
        f = open(path(s), 'a')
        run[s] = [subprocess.Popen(argv(s, end-time.time(), last.get(s, 0)), stdout=f, stderr=f), f, -1, time.time()]
    def line(tag):
        print(f'{tag} {time.strftime("%H:%M:%S")} elapsed={int(time.time()-t0)}s sets={n["sets"]} alive={len(run)}/{procs} '
              f'crashes={n["crash"]} stalls={n["stall"]}', flush=True)
    try:
        for s in range(procs): start(s)
        while run and not reason and time.time() < end:
            time.sleep(min(2, beat))
            for s, r in list(run.items()):
                p, f, size, when = r
                if os.path.getsize(path(s)) != size: r[2:] = os.path.getsize(path(s)), time.time()
                stalled = time.time()-r[3] > stall
                if stalled: p.kill(); p.wait()
                code = p.poll(); read(s)
                if code is None: continue
                f.close(); del run[s]
                if code == 0 and not stalled: continue
                n['stall' if stalled else 'crash'] += 1; row[s] += 1
                bad = n['crash']+n['stall']
                if row[s] >= 3: reason = f'seed {s} failed 3 times in a row with nothing finished'
                elif bad > floor and bad > rate*n['sets']: reason = f'{bad} crashes/stalls in {n["sets"]} sets'
                elif time.time() < end: start(s)
            if time.time() >= next_beat: line('HEARTBEAT'); next_beat = time.time()+beat
        if not reason and not run and time.time() < end-60: reason = 'all workers ended before the limit'
    finally:
        for s, (p, f, *_) in run.items(): p.kill(); p.wait(); f.close(); read(s)
    line('END'); print(f'STOPPED EARLY: {reason}' if reason else 'finished', dict(n), flush=True)
    return 1 if reason else 0

def watch(log, cap, stale=1800, grace=600, poll=60):
    """returns (which wakes the session) on END, on 30 min without a heartbeat or new sets, or past the cap."""
    t0 = seen = time.time(); sets = None
    while True:
        time.sleep(poll)
        try: beats = [l for l in open(log, errors='replace') if l.startswith(('HEARTBEAT', 'END'))]
        except OSError: beats = []
        if beats and beats[-1].startswith('END'): print('WATCH run ended:', beats[-1].strip()); return 0
        now = beats[-1].split(' sets=')[1].split()[0] if beats else None
        if now != sets: sets, seen = now, time.time()
        age = time.time()-os.path.getmtime(log) if os.path.exists(log) else time.time()-t0
        if age > stale or time.time()-seen > stale:
            print(f'WATCH STALE: log age {int(age)}s, sets={sets} unchanged {int(time.time()-seen)}s'); return 2
        if time.time()-t0 > cap+grace: print(f'WATCH PAST CAP: {cap}s, no END line'); return 3

if __name__ == '__main__' and sys.argv[1] == 'watch':
    sys.exit(watch(sys.argv[2], float(sys.argv[3])))
