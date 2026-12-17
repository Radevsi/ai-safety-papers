"""Make a personal offline folder from the reading list. Requires Python 3 and curl."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path.home() / 'Downloads' / 'ai-safety-papers'


def verify(path, checksum):
    with path.open('rb') as src:
        if src.read(5) != b'%PDF-':
            raise ValueError('not a PDF')
        src.seek(0)
        sha = hashlib.sha256()
        for block in iter(lambda: src.read(65536), b''):
            sha.update(block)
    if sha.hexdigest() != checksum:
        raise ValueError('different version or incomplete PDF')


def save(paper):
    name = paper['filename']
    if not re.fullmatch(r'[0-9]{2}-[a-z0-9-]+\.pdf', name):
        raise ValueError('unexpected filename')
    dest = OUT / name
    if dest.exists():
        verify(dest, paper['preferred_sha256'])
        return 'already present'
    with tempfile.TemporaryDirectory(dir=OUT) as tmp:
        path = Path(tmp) / name
        if paper.get('local_sha256') == paper['preferred_sha256'] and (HERE / name).is_file():
            shutil.copyfile(HERE / name, path)
        else:
            url = paper['preferred_pdf']
            if url.startswith('https://arxiv.org/'):
                time.sleep(3.1)
            subprocess.run(['curl', '--disable', '--fail', '--silent', '--show-error',
                            '--location', '--proto', '=https', '--max-time', '120',
                            '--retry', '2', '--output', str(path), '--url', url], check=True)
        verify(path, paper['preferred_sha256'])
        with path.open('rb') as src, dest.open('xb') as dst:
            shutil.copyfileobj(src, dst)
    return paper['version']


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    sources = json.loads((HERE / 'sources.json').read_text(encoding='utf-8'))
    failed = 0
    for paper in sources.values():
        try:
            print(paper['filename'], save(paper), flush=True)
        except (OSError, ValueError, subprocess.CalledProcessError) as exc:
            print(paper['filename'], exc, paper['preferred_pdf'], file=sys.stderr)
            failed += 1
    print(f'{len(sources)-failed}/{len(sources)} verified in {OUT}')
    return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())
