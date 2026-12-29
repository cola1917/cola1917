#!/usr/bin/env python3
"""Validate profile READMEs, PR evidence, links, and generated ledger. Stdlib only."""
import argparse
import concurrent.futures
import importlib.util
import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('sync', ROOT / 'scripts/update_contributions.py')
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

DOCS = ('README.md', 'README.zh-CN.md', 'CONTRIBUTIONS.md', 'MAINTENANCE.md')
BADGE_PREFIX = 'https://img.shields.io/badge/'
SECRET_PATTERNS = [r'gh[pousr]_[A-Za-z0-9]{30,}', r'github_pat_[A-Za-z0-9_]{30,}',
                   r'-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----',
                   r'https?://(?:localhost|127\.0\.0\.1|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+)(?:[:/]|$)',
                   r'https?://172\.(?:1[6-9]|2\d|3[01])\.(?:[:/]|$)']


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_readme(text, name):
    require(bool(text.strip()), f'Empty profile README: {name}')
    require('<!-- BEGIN AUTO:' not in text and '<!-- END AUTO:' not in text,
            f'Obsolete generated-region marker in {name}')
    require(not re.search(r'<(?:script|iframe|object|embed|style|img)\b', text, re.I),
            f'Unsafe or disallowed HTML tag in {name}')
    require(not re.search(r'\bon[a-z]+\s*=', text, re.I), f'Inline event handler in {name}')
    images = re.findall(r'!\[([^\]]*)\]\(([^)]+)\)', text)
    for alt, url in images:
        require(bool(alt.strip()), f'Missing image alternative text in {name}')
        require(url.startswith(BADGE_PREFIX), f'Only static shields.io badges allowed in {name}: {url}')
    require(len(images) >= 8, f'Expected the skills badge row in {name}')
    require('mailto:colawang1997@outlook.com' in text, f'Missing contact mail link in {name}')
    require('[Contribution Ledger](CONTRIBUTIONS.md)' in text or '[贡献账本](CONTRIBUTIONS.md)' in text,
            f'Missing contribution ledger link in {name}')
    if name == 'README.md':
        require('looking for opportunities' in text, 'Missing job-seeking statement in English README')
    else:
        require('寻找' in text and '工作机会' in text, 'Missing job-seeking statement in Chinese README')


def remote_pr(pr):
    result = sync.api(f'repos/{pr["repository"]}/pulls/{pr["number"]}')
    require(result['user']['login'] == pr['author'], f'Author changed: {pr["url"]}')
    require(result['merged'] and result['merged_at'] == pr['merged_at'], f'Merge mismatch: {pr["url"]}')
    require(result['html_url'] == pr['url'], f'Canonical URL mismatch: {pr["url"]}')
    require(result['base']['repo']['full_name'] == pr['repository'], 'Base repository mismatch')
    require(not result['base']['repo']['private'], 'Non-public PR')
    return remote_url(pr['url'])


def remote_url(url):
    request = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'ProfileEvidenceValidator/1.0'})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                require(response.status == 200, f'Broken external link: {url}')
            break
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            permanent_http = isinstance(error, urllib.error.HTTPError) and 400 <= error.code < 500 and error.code != 429
            if attempt or permanent_http:
                raise AssertionError(f'External link check inconclusive: {url}: {error}') from error
    return url


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    data = json.loads((ROOT / 'data/merged_prs.json').read_text(encoding='utf-8'))
    editorial = json.loads((ROOT / 'data/editorial.json').read_text(encoding='utf-8'))
    require(data['collection']['complete'], 'Incomplete collection')
    require(ROOT.name == data['username'] == editorial['username'], 'Profile repository/author naming mismatch')
    records = data['pull_requests']
    require(len({p['url'] for p in records}) == len(records), 'Duplicate PR')
    require(len(records) == data['collection']['verified_public_prs'], 'Count mismatch')
    require(len(records) + len(data['excluded']) + data['collection']['non_public_matches_omitted'] ==
            data['collection']['search_matches'], 'Unaccounted search match')
    for p in records:
        require(p['author'] == data['username'] and bool(p['merged_at']), 'Unverified author or merge')
        require(p['url'] == f'https://github.com/{p["repository"]}/pull/{p["number"]}', 'PR URL mismatch')
        require(p['evidence']['verification_status'] == 'verified', 'Unverified record')
        require(all(p['evidence'][k] for k in ('author_matches', 'merged', 'public_base_repository', 'files_complete')),
                'Evidence invariant failed')
        if p['repository_category'] == 'verified_upstream':
            require(p['repository'] in sync.UPSTREAM and not p['repository_fork'], 'Fork counted as upstream')
        require(bool(p['technical_summary']), 'Missing summary')
    output = sync.generate(ROOT, data)
    for name, value in output.items():
        require((ROOT / name).read_bytes() == value.encode(), f'Stale generated file: {name}')
    check_readme((ROOT / 'README.md').read_text(encoding='utf-8'), 'README.md')
    check_readme((ROOT / 'README.zh-CN.md').read_text(encoding='utf-8'), 'README.zh-CN.md')
    # Scan repository sources only. Do not read .git, ignored local evidence, or external private files.
    sources = [p for p in ROOT.rglob('*') if p.is_file() and
               not any(part in {'.git', '.local', '__pycache__'} for part in p.relative_to(ROOT).parts)]
    for source in sources:
        text = source.read_text(encoding='utf-8')
        for pattern in SECRET_PATTERNS:
            require(not re.search(pattern, text), f'Possible credential/internal address in {source.relative_to(ROOT)}')
    links = set()
    for name in DOCS:
        text = (ROOT / name).read_text(encoding='utf-8')
        for link in re.findall(r'\]\(([^)]+)\)', text) + re.findall(r'href="([^"]+)"', text):
            if link.startswith('mailto:'):
                continue
            if link.startswith('https://'):
                links.add(link)
            else:
                require(not link.startswith(('http:', 'file:', '/')), f'Unsupported link: {link}')
                require((ROOT / link.split('#')[0]).is_file(), f'Broken local link: {link}')
    checked = []
    if args.online:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            checked = list(pool.map(remote_pr, records))
        print(f'PR author/merge/HTTP checks passed: {len(checked)}.', flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            futures = [pool.submit(remote_url, url) for url in sorted(links - set(checked))]
            for future in concurrent.futures.as_completed(futures):
                checked.append(future.result())
    result = {'offline_checks': 'passed', 'verified_public_prs': len(records),
              'verified_upstream_prs': sum(p['repository_category'] == 'verified_upstream' for p in records),
              'excluded_bot_authored_matches': len(data['excluded']), 'remote_mode': args.online,
              'checked_urls': sorted(checked), 'external_document_urls': len(links),
              'source_files_scanned': len(sources), 'secrets_or_internal_addresses_detected': False}
    sync.write_changed(ROOT / '.local/validation.json', sync.dumps(result))
    print(json.dumps({k: v for k, v in result.items() if k != 'checked_urls'}, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
