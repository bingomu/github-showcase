import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/github-showcase'
sys.path.insert(0, str(SKILL / 'scripts'))
import github_health as health

spec = importlib.util.spec_from_file_location('release_builder', ROOT / 'scripts/build_release.py')
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)
installer_spec = importlib.util.spec_from_file_location('installer', ROOT / 'scripts/install_skill.py')
installer = importlib.util.module_from_spec(installer_spec)
installer_spec.loader.exec_module(installer)


class HealthTests(unittest.TestCase):
    def test_partial_access_does_not_look_like_zero_alerts(self):
        endpoints = []

        def query(endpoint, paginate=False):
            self.assertTrue(endpoint.startswith('repos/example/tool/'))
            endpoints.append(endpoint)
            if '/dependabot/' in endpoint:
                raise ValueError('GitHub read failed (HTTP 403)')
            if '/actions/runs' in endpoint:
                self.assertFalse(paginate)
                return {'workflow_runs': []}
            self.assertTrue(paginate)
            return []

        result = health.collect('example/tool', query)
        self.assertEqual(len(endpoints), 4)
        self.assertEqual(result['status'], 'partial')
        self.assertEqual(result['unavailable'], ['open_dependabot_alerts'])
        self.assertNotIn('count', result['collections']['open_dependabot_alerts'])
        self.assertIn('20', result['collections']['recent_workflow_runs']['scope'])

    def test_issue_and_pull_request_kinds_remain_distinct(self):
        def query(endpoint, paginate=False):
            if '/issues?' in endpoint:
                return [dict(number=1, title='A bug', html_url='https://github.com/example/tool/issues/1'),
                        dict(number=2, title='A fix', html_url='https://github.com/example/tool/pull/2', pull_request={})]
            return {'workflow_runs': []} if '/actions/runs' in endpoint else []

        result = health.collect('example/tool', query)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual([i['kind'] for i in result['collections']['open_issues_and_prs']['items']], ['issue', 'pull_request'])

    def test_invalid_scope_never_reaches_network(self):
        for repo in ['https://github.com/a/b', '../b', 'a/b/c', 'a/b?x=1', 'a/..']:
            with self.subTest(repo=repo), patch.object(health, 'fetch') as fetch:
                with self.assertRaises(ValueError):
                    health.collect(repo, fetch)
                fetch.assert_not_called()

    def test_transport_is_get_and_flattens_all_pages(self):
        result = subprocess.CompletedProcess([], 0, '[[{"id":1}], [{"id":2}]]', '')
        with patch.object(health.subprocess, 'run', return_value=result) as run:
            self.assertEqual(health.fetch('repos/a/b/issues', paginate=True), [{'id': 1}, {'id': 2}])
        args = run.call_args.args[0]
        self.assertEqual(args[args.index('--method') + 1], 'GET')
        self.assertIn('--paginate', args)
        self.assertIn('--slurp', args)

    def test_existing_snapshot_is_protected_before_network_access(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'health.json'
            output.write_text('original', encoding='utf-8')
            with patch.object(health, 'collect') as collect:
                self.assertEqual(health.main(['--repo', 'example/tool', '--output', str(output)]), 1)
                collect.assert_not_called()
            self.assertEqual(output.read_text(), 'original')


class ReleaseTests(unittest.TestCase):
    def test_selected_hosts_install_identical_complete_packages(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            expected = {
                'codex': 'custom-codex/skills/github-showcase',
                'claude-code': '.claude/skills/github-showcase',
                'deepseek-harness': 'custom-dsh/skills/github-showcase',
                'antigravity': '.gemini/config/skills/github-showcase',
                'zcode': '.zcode/skills/github-showcase',
                'kimi-code': '.config/agents/skills/github-showcase',
                'agents': '.agents/skills/github-showcase',
            }
            env = {'CODEX_HOME': str(home / 'custom-codex'), 'DSH_HOME': str(home / 'custom-dsh')}
            with patch.object(installer.Path, 'home', return_value=home), patch.dict(os.environ, env):
                for host, relative in expected.items():
                    with self.subTest(host=host):
                        self.assertEqual(installer.main(['--host', host]), 0)
                        destination = home / relative
                        for source in SKILL.rglob('*'):
                            if source.is_file() and '__pycache__' not in source.parts and source.suffix != '.pyc' and source.name != '.DS_Store':
                                self.assertEqual((destination / source.relative_to(SKILL)).read_bytes(), source.read_bytes())
                        self.assertEqual(installer.main(['--host', host]), 1)

    def test_kimi_keeps_existing_generic_collection_visible(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            existing = home / '.agents/skills/other-skill'
            existing.mkdir(parents=True)
            (existing / 'SKILL.md').write_text('user skill')
            with patch.object(installer.Path, 'home', return_value=home):
                self.assertEqual(installer.main(['--host', 'kimi-code']), 0)
            self.assertFalse((home / '.config/agents/skills').exists())
            self.assertEqual((existing / 'SKILL.md').read_text(), 'user skill')
            self.assertTrue((existing.parent / 'github-showcase/SKILL.md').exists())

    def test_dry_run_and_explicit_destination_do_not_touch_host_root(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            destination = home / 'chosen/github-showcase'
            with patch.object(installer.Path, 'home', return_value=home):
                args = ['--host', 'claude-code', '--dest', str(destination)]
                self.assertEqual(installer.main(args + ['--dry-run']), 0)
                self.assertFalse(destination.parent.exists())
                self.assertEqual(installer.main(args), 0)
            self.assertFalse((home / '.claude').exists())
            (destination / 'SKILL.md').write_text('local customization')
            self.assertEqual(installer.main(args), 1)
            self.assertEqual((destination / 'SKILL.md').read_text(), 'local customization')

    def test_archive_is_reproducible_complete_and_checksums_match(self):
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            first, checksum = release.build(SKILL, directory / 'one', 'v0.4.0')
            second, _ = release.build(SKILL, directory / 'two', 'v0.4.0')
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(checksum.read_text().split()[0], hashlib.sha256(first.read_bytes()).hexdigest())
            with zipfile.ZipFile(first) as archive:
                names = archive.namelist()
                self.assertIn('github-showcase/SKILL.md', names)
                self.assertIn('github-showcase/LICENSE', names)
                self.assertIn('github-showcase/scripts/github_health.py', names)
                self.assertFalse(any('__pycache__' in name or name.endswith('.pyc') for name in names))
                for name in names:
                    path = SKILL / Path(name).relative_to('github-showcase')
                    self.assertEqual(archive.read(name), path.read_bytes())
            with self.assertRaises(FileExistsError):
                release.build(SKILL, directory / 'one', 'v0.4.0')
            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_package_refuses_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            source = directory / 'source'
            source.mkdir()
            (source / 'SKILL.md').write_text('fixture')
            (source / 'LICENSE').write_text('fixture')
            (directory / 'private.txt').write_text('outside fixture')
            (source / 'outside').symlink_to(directory / 'private.txt')
            with self.assertRaisesRegex(ValueError, 'symlinks'):
                release.build(source, directory / 'out', 'v0.4.0')
            self.assertFalse((directory / 'out').exists())

    def test_local_installer_respects_codex_home_without_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            env = dict(os.environ, CODEX_HOME=directory)
            command = [sys.executable, str(ROOT / 'scripts/install_skill.py')]
            result = subprocess.run(command, env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            entry = Path(directory) / 'skills/github-showcase/SKILL.md'
            self.assertEqual(entry.read_bytes(), (SKILL / 'SKILL.md').read_bytes())
            result = subprocess.run(command, env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(entry.read_bytes(), (SKILL / 'SKILL.md').read_bytes())


if __name__ == '__main__':
    unittest.main()
