import json
import subprocess
import sys

for total, expected in [(49, 5), (50, 0), (51, 0)]:
    actual = subprocess.check_output([sys.executable, '-I', '-B', 'src/shipping.py'], input=json.dumps(total).encode())
    if json.loads(actual) != expected:
        raise SystemExit(f'Unexpected shipping fee for {total}')
