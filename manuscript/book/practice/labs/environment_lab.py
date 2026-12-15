# Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.
"""Offline archive execution fixture; not a native installation test."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

APP = '''import os, sys, zipfile
with zipfile.ZipFile(sys.argv[0]) as archive:
    try:
        raw = archive.read('payload.txt')
    except KeyError:
        print('MISSING_PAYLOAD')
        sys.exit(1)
text = raw.decode('utf-8').replace('\\r\\n', '\\n').rstrip('\\n')
mode = os.environ.get('HARBOR_MODE', 'normal')
print(text if mode == 'normal' else text.upper())
'''


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build(path, payload, year=2020):
    with zipfile.ZipFile(path, 'w') as archive:
        archive.writestr(zipfile.ZipInfo('__main__.py', (year, 1, 1, 0, 0, 0)), APP)
        if payload is not None:
            archive.writestr(zipfile.ZipInfo('payload.txt', (year, 1, 1, 0, 0, 0)), payload)
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise AssertionError('archive CRC failure')
    return digest(path.read_bytes())


def execute(path, cwd, mode):
    env = os.environ.copy()
    env['HARBOR_MODE'] = mode
    run = subprocess.run([sys.executable, '-I', str(path)], cwd=cwd, env=env,
                         capture_output=True, text=True, encoding='utf-8', timeout=10)
    if run.stderr:
        raise AssertionError(run.stderr)
    return run.returncode, run.stdout.rstrip('\r\n')


def main():
    with tempfile.TemporaryDirectory(prefix='harbor-lab-') as tmp:
        root = Path(tmp).resolve()
        other = root / 'other'
        other.mkdir()
        specs = {'lf': (b'ready\n', 2020), 'crlf': (b'ready\r\n', 2020),
                 'metadata': (b'ready\n', 2021), 'wrong': (b'wrong\n', 2020),
                 'missing': (None, 2020)}
        ids = {name: build(root / (name + '.pyz'), *spec)
               for name, spec in specs.items()}
        # Rebuild with exactly the same specified inputs.
        rebuilt = build(root / 'rebuilt.pyz', *specs['lf'])
        cases = [('baseline', 'lf', root, 'normal', 0, 'ready'),
                 ('different_cwd', 'lf', other, 'normal', 0, 'ready'),
                 ('changed_mode', 'lf', root, 'upper', 0, 'READY'),
                 ('crlf_bytes', 'crlf', root, 'normal', 0, 'ready'),
                 ('metadata_change', 'metadata', root, 'normal', 0, 'ready'),
                 ('wrong_payload', 'wrong', root, 'normal', 0, 'wrong'),
                 ('missing_payload', 'missing', root, 'normal', 1, 'MISSING_PAYLOAD')]
        rows = []
        for name, artifact, cwd, mode, code, output in cases:
            path = root / (artifact + '.pyz')
            actual = execute(path, cwd, mode)
            if actual != (code, output) or digest(path.read_bytes()) != ids[artifact]:
                raise AssertionError((name, actual))
            rows.append(dict(case=name, same_artifact=ids[artifact] == ids['lf'],
                             exit=actual[0], output=actual[1],
                             oracle_pass=actual == (0, 'ready')))
        identity = dict(rebuild_equal=rebuilt == ids['lf'],
                        crlf_artifact_equal=ids['crlf'] == ids['lf'],
                        metadata_artifact_equal=ids['metadata'] == ids['lf'],
                        raw_payload_equal=specs['lf'][0] == specs['crlf'][0],
                        normalized_payload_equal=specs['lf'][0].replace(b'\r\n', b'\n') == specs['crlf'][0].replace(b'\r\n', b'\n'))
        if list(identity.values()) != [True, False, False, False, True]:
            raise AssertionError(identity)
        if [r['case'] for r in rows if r['exit'] == 0 and not r['oracle_pass']] != ['changed_mode', 'wrong_payload']:
            raise AssertionError(rows)
        print(json.dumps(dict(scope='constructed archive fixture, actual local subprocesses',
                              cases=rows, identity=identity), indent=2))


if __name__ == '__main__':
    main()
