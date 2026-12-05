from pathlib import Path
import csv
import hashlib
import ssl
import time
import urllib.error
import urllib.request
import zipfile
import truststore

ROOT = Path.cwd()
context = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)


def download(url, path):
    request = urllib.request.Request(url, headers={'User-Agent': 'APS360 data preparation'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=120, context=context) as response:
                path.write_bytes(response.read())
            return
        except (OSError, urllib.error.URLError):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def prepare(manifest, folder, archive, prefix):
    manifest_path = ROOT / 'data' / manifest
    with manifest_path.open(newline='', encoding='utf-8') as file:
        rows = list(csv.DictReader(file))
    archive.write(manifest_path, prefix + 'manifest.csv')
    for row in rows:
        path = ROOT / folder / row['path']
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            download(row['source_url'], path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != row['sha256']:
            path.unlink()
            raise ValueError('Recording checksum differs: ' + row['note_id'])
        archive.write(path, prefix + row['path'])
        print(row['note_id'])


archive_path = ROOT / 'iowa_test_data.zip'
if archive_path.exists():
    with zipfile.ZipFile(archive_path) as archive:
        complete = 'data/iowa/cello/manifest.csv' in archive.namelist()
else:
    complete = False

if not complete:
    # Reuse the original recordings if an older Iowa-only archive exists.
    if archive_path.exists():
        with zipfile.ZipFile(archive_path) as archive:
            archive.extractall(ROOT)
    temporary = archive_path.with_suffix('.tmp')
    with zipfile.ZipFile(temporary, 'w', zipfile.ZIP_DEFLATED) as archive:
        prepare('iowa_manifest.csv', 'data/iowa', archive, 'data/iowa/')
        prepare('cello_manifest.csv', 'data/iowa/cello', archive, 'data/iowa/cello/')
    temporary.replace(archive_path)
