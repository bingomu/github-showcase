#!/usr/bin/env python3
"""Read a repository-scoped GitHub maintenance snapshot through authenticated gh.

No replies, status changes, merges or notification mutations. Partial failures
stay unavailable instead of becoming empty successful lists. Python 3.9+.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys


def repository(value):
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', value):
        raise ValueError('Use a repository in OWNER/REPO form')
    if any(part in {'.', '..'} for part in value.split('/')):
        raise ValueError('Invalid repository name')
    return value


def fetch(endpoint, paginate=False):
    command = ['gh', 'api', '--method', 'GET', '-H', 'Accept: application/vnd.github+json', endpoint]
    if paginate:
        command += ['--paginate', '--slurp']
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=120)
    except FileNotFoundError as error:
        raise ValueError('GitHub CLI (gh) is not installed') from error
    except subprocess.TimeoutExpired as error:
        raise ValueError('GitHub read timed out; no changes were requested') from error
    if result.returncode:
        code = re.search(r'HTTP (\d{3})', result.stderr)
        raise ValueError('GitHub read failed' + (' (HTTP ' + code[1] + ')' if code else '') + '; check account, access and repository settings')
    try:
        payload = json.loads(result.stdout)
        if paginate:
            if not isinstance(payload, list) or any(not isinstance(page, list) for page in payload):
                raise ValueError('Unexpected paginated GitHub response')
            payload = [entry for page in payload for entry in page]
        return payload
    except json.JSONDecodeError as error:
        raise ValueError('GitHub returned invalid JSON') from error


def collect(repo, query=fetch):
    repo = repository(repo)
    prefix = 'repos/' + repo
    report = {'repository': repo, 'read_only': True,
              'checked_at': datetime.now(timezone.utc).isoformat(),
              'collections': {}, 'unavailable': []}

    def read(name, endpoint, summarize, paginate=True, scope='All pages returned by the repository endpoint'):
        try:
            payload = query(prefix + endpoint, paginate=paginate)
            items = summarize(payload)
            report['collections'][name] = {'status': 'available', 'scope': scope, 'count': len(items), 'items': items}
        except (ValueError, KeyError, TypeError, OSError) as error:
            report['collections'][name] = {'status': 'unavailable', 'scope': scope, 'error': str(error)}
            report['unavailable'].append(name)

    def issue_items(items):
        return [{'number': item['number'], 'kind': 'pull_request' if 'pull_request' in item else 'issue',
                 'title': item['title'], 'url': item['html_url'], 'updated_at': item.get('updated_at'),
                 'author': (item.get('user') or {}).get('login')} for item in items]

    read('open_issues_and_prs', '/issues?state=open&per_page=100', issue_items)
    read('notifications', '/notifications?all=true&per_page=100', lambda items: [
        {'id': item['id'], 'title': item['subject']['title'], 'type': item['subject']['type'],
         'subject_api_url': item['subject'].get('url'), 'reason': item.get('reason'),
         'unread': item.get('unread'), 'updated_at': item.get('updated_at')} for item in items],
         scope='All repository notifications returned by GitHub within its retention rules; no read state changed')
    read('recent_workflow_runs', '/actions/runs?per_page=20', lambda payload: [
        {'id': item['id'], 'name': item.get('name'), 'status': item['status'],
         'conclusion': item.get('conclusion'), 'url': item['html_url'], 'head_sha': item.get('head_sha')}
        for item in payload['workflow_runs']], paginate=False, scope='Most recent 20 runs only; not a complete failure history')
    read('open_dependabot_alerts', '/dependabot/alerts?state=open&per_page=100', lambda items: [
        {'number': item['number'], 'title': item['security_advisory']['summary'],
         'severity': item['security_advisory'].get('severity'), 'url': item['html_url']}
        for item in items])
    report['status'] = 'partial' if report['unavailable'] else 'complete'
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True, type=repository)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args(argv)
    try:
        # Fail before network reads when a destination is already occupied.
        if args.output and (args.output.exists() or args.output.is_symlink()):
            raise FileExistsError('Output already exists; use a new snapshot file')
        report = collect(args.repo)
        body = json.dumps(report, ensure_ascii=False, indent=2) + '\n'
        if args.output:
            with args.output.open('x', encoding='utf-8') as handle:
                handle.write(body)
            print('Created ' + str(args.output))
            print('Status: ' + report['status'])
            if report['unavailable']:
                print('Unavailable: ' + ', '.join(report['unavailable']))
        else:
            print(body, end='')
        return 2 if report['unavailable'] else 0
    except (OSError, ValueError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
