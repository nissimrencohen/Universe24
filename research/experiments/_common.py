import json, subprocess, sys, platform
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'research'))
RUNS = ROOT / 'research' / 'runs'

def provenance():
    commit = subprocess.run(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    import numpy, universe24
    return {'commit': commit, 'python': sys.version.split()[0], 'numpy': numpy.__version__,
            'universe24': universe24.__version__, 'platform': platform.platform()}

def save(exp_id, data):
    out = RUNS / exp_id
    out.mkdir(parents=True, exist_ok=True)
    data = {'experiment': exp_id, 'provenance': provenance(), **data}
    (out / 'result.json').write_text(json.dumps(data, indent=1, default=str) + '\n')
    return out / 'result.json'
