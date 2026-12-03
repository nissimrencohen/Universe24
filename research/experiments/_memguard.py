"""Addendum A4 memory guard: print the estimated peak (GB) of a job; exit 3 if above the 13 GB limit.

Usage: python _memguard.py <job>. Estimates are explicit sums of the large arrays each job holds at
its peak (state vectors, index caches, entropy blocks, temporaries), rounded up.
"""
import sys

GB = 1024 ** 3
LIMIT = 13.0
c64, c128, i32 = 8, 16, 4


def est(job):
    if job.startswith('E12_'):
        dim = {'A3': 695520, 'A4': 27646920, 'B6': 12271512}[job[4:]]
        ncell = 8 if job.endswith('B6') else 27
        # rows cache (ncell x dim int32) + configs + E + S + 4 working vectors + entropy-free
        return (ncell * dim * i32 + dim * 8 + dim * c128 + dim * 9 + 4 * dim * c128) / GB + 0.5
    if job.startswith('E13_'):
        n = 2 ** 27
        # psi (dR=2) + mix temporary (1/4), or, at the 2^14-side entropy (lean S_side, revised after
        # the first attempts were OOM-killed): psi + Gram c64 + Gram c128 + eigvalsh's c128 copy.
        # Measured peak of the entropy stage at full size: 8.5 GB RSS.
        g = (2 ** 14) ** 2
        traj = max(2 * n * c64 * 1.25, 2 * n * c64 + g * c64 + 2 * g * c128) / GB
        # popcount mask (int64 idx + int8) + Haar generation + OTOC: psi0 + x + V/W float32
        otoc = (n * 8 + n + 2 * n * c64 + 2 * n * 4 + 2 * n * 8) / GB
        return max(traj, otoc) + 0.5
    if job.startswith('E14_'):
        n = 2 ** 24
        # psi dR=6 + tensordot copy + entropy: permuted copy + parity block copy + dest/sign + Gram
        return (6 * n * c128 * 3 + 6 * n * c128 * 0.5 + n * 16 + 2 * (4096 * 6) ** 2 * c128 / 4) / GB + 0.5
    raise ValueError(job)


if __name__ == '__main__':
    job = sys.argv[1]
    g = est(job)
    print(f'MEMGUARD {job}: estimated peak {g:.1f} GB (limit {LIMIT} GB)')
    sys.exit(3 if g > LIMIT else 0)
