"""Verify the Zenodo v2.0 archive and reproduce the published checks."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
from urllib.request import urlopen
from zipfile import ZipFile

NAME = 'Indoor_Positioning_Continuity_Data_and_Code'
URL = f'https://zenodo.org/records/24816586/files/{NAME}.zip?download=1'
SHA256 = 'de7bc288f727049a90c32f3bc23d1aef6164f27d809f02cb6e95c02fa98a57ed'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='New directory for this run')
    parser.add_argument('--archive', type=Path, help='Existing Zenodo v2.0 ZIP')
    parser.add_argument('--full', action='store_true', help='Check all 15 recovery comparisons with NumPy')
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    archive = args.archive
    if archive is None:
        archive = out / (NAME + '.zip')
        with urlopen(URL, timeout=90) as response:
            archive.write_bytes(response.read())
    if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA256:
        raise SystemExit('Archive differs from Zenodo v2.0. No files extracted or run.')
    with ZipFile(archive) as release:
        release.extractall(out)
    root = out / NAME
    code = root / '05_Reproduction_Code'
    results = out / 'checks'
    subprocess.run([sys.executable, code / 'check_replay.py', results], check=True)
    for name in ('Common_denominator.csv', 'Nearby_limits.csv', 'Run7_errors.csv'):
        saved = root / '04_Experimental_Results' / name
        if (results / name).read_bytes() != saved.read_bytes():
            raise SystemExit(f'Mismatch in {name}')
    print('All three result files match Zenodo version 2.0.')
    if args.full:
        subprocess.run([sys.executable, code / 'Reproduce.py', out / 'full'], cwd=code, check=True)


if __name__ == '__main__':
    main()
