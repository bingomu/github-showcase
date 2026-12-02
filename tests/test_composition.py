import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/github-showcase'
sys.path.insert(0, str(SKILL / 'scripts'))
import compose_readme as composer
from check_readme import check
from render_template import TOKEN, render


def fixture():
    return json.loads((ROOT / 'examples/modular/compact.plan.json').read_text(encoding='utf-8'))


class CompositionTests(unittest.TestCase):
    def test_combined_sections_preserve_all_required_declarations(self):
        body, report = composer.compose(fixture())
        self.assertEqual(report['section_count'], 5)
        self.assertEqual(len(report['declared_coverage']), 14)
        self.assertEqual(report['warnings'], [])
        self.assertNotIn('{{', body)

    def test_missing_core_or_triggered_condition_fails(self):
        for missing in ['value', 'costs', 'first-success', 'lifecycle']:
            plan = fixture()
            for section in plan['sections']:
                section['covers'] = [c for c in section.get('covers', [section['module']]) if c != missing]
            with self.subTest(missing=missing), self.assertRaisesRegex(ValueError, 'Missing required information:.*' + missing):
                composer.compose(plan)

    def test_unknown_conditions_remain_explicit(self):
        for condition in [None, 'absent']:
            plan = fixture()
            if condition is None:
                plan['context']['has_costs'] = None
            else:
                del plan['context']['has_costs']
            _, report = composer.compose(plan)
            self.assertEqual(report['unresolved_conditions'], ['has_costs'])
            self.assertIn('Unknown condition: has_costs', report['warnings'])

    def test_invalid_flags_and_sections_fail(self):
        cases = []
        for value in ['false', 0, [], {}]:
            plan = fixture()
            plan['context']['has_costs'] = value
            cases.append(plan)
        plan = fixture()
        plan['context']['imaginary_flag'] = False
        cases.append(plan)
        for key, value in [('id', 'requirements'), ('module', 'imaginary'), ('variant', 'imaginary'), ('facts', {'NAME': ''}), ('covers', ['imaginary'])]:
            plan = fixture()
            plan['sections'][0][key] = value
            cases.append(plan)
        for plan in cases:
            with self.subTest(plan=plan), self.assertRaises(ValueError):
                composer.compose(plan)

    def test_bundled_module_path_cannot_escape_including_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / 'skill'
            shutil.copytree(SKILL, target, ignore=shutil.ignore_patterns('__pycache__'))
            outside = base / 'outside.md'
            outside.write_text('# {{NAME}}\n{{ONE_SENTENCE}}\n', encoding='utf-8')
            link = target / 'assets/escape.md'
            link.symlink_to(outside)
            catalogue = target / 'assets/module-library.json'
            original = json.loads(catalogue.read_text())
            for relative in ['../outside.md', 'assets/escape.md']:
                changed = copy.deepcopy(original)
                changed['modules']['identity']['variants']['compact'] = relative
                catalogue.write_text(json.dumps(changed), encoding='utf-8')
                with self.subTest(relative=relative), self.assertRaisesRegex(ValueError, 'escapes'):
                    composer.compose(fixture(), target)

    def test_commercial_placement_warning(self):
        plan = fixture()
        template = (SKILL / 'assets/modules/06-ad-text.md').read_text(encoding='utf-8')
        plan['sections'].insert(1, dict(id='advertisement', module='ad-text', variant='default',
            facts={token: 'Explicitly fictional fixture' for token in TOKEN.findall(template)}))
        _, report = composer.compose(plan)
        self.assertTrue(any('commercial content' in warning for warning in report['warnings']))

    def test_examples_replay_and_pass_static_link_checks(self):
        for name in ['guided', 'compact', 'english/guided', 'english/compact']:
            path = ROOT / 'examples/modular' / (name + '.md')
            manifest = json.loads(path.with_suffix('.plan.json').read_text(encoding='utf-8'))
            body, report = composer.compose(manifest)
            self.assertEqual(body, path.read_text(encoding='utf-8'))
            self.assertEqual(report['warnings'], [])
            self.assertEqual(check(path, ROOT)['issues'], [])

    def test_catalogue_and_preset_dependencies_resolve(self):
        library = composer.load_library()
        modules = library['modules']
        self.assertEqual(len(modules), 34)
        for mid, module in modules.items():
            with self.subTest(module=mid):
                for field in ['label', 'requirement', 'question', 'needs', 'placement', 'missing', 'acceptance', 'variants']:
                    self.assertTrue(module[field], field)
                if module['requirement'] == 'conditional':
                    self.assertIn(module['when'], library['conditions'])
                for relative in module['variants'].values():
                    path = (SKILL / relative).resolve()
                    self.assertTrue(path.is_relative_to(SKILL / 'assets'))
                    template = path.read_text(encoding='utf-8')
                    rendered = render(template, {token: 'Synthetic fixture for ' + token for token in TOKEN.findall(template)})
                    self.assertNotIn('{{', rendered)
        presets = json.loads((SKILL / 'assets/presets.json').read_text(encoding='utf-8'))
        self.assertEqual(len(presets), 12)
        for preset in presets.values():
            self.assertFalse(set(preset['suggested_order']) - set(modules))
            for mid, variant in preset['preferred_variants'].items():
                self.assertIn(variant, modules[mid]['variants'])

    def test_standalone_copy_runs_without_repository_dependencies(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'skill'
            shutil.copytree(SKILL, target, ignore=shutil.ignore_patterns('__pycache__'))
            result = subprocess.run([sys.executable, str(target / 'scripts/compose_readme.py'),
                '--manifest', str(ROOT / 'examples/modular/compact.plan.json'), '--check'],
                cwd=directory, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)['warnings'], [])

    def test_cli_unknown_condition_exits_two_and_preserves_existing_output(self):
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            path, output = directory / 'plan.json', directory / 'out.md'
            plan = fixture()
            plan['context']['has_costs'] = None
            path.write_text(json.dumps(plan), encoding='utf-8')
            command = [sys.executable, str(SKILL / 'scripts/compose_readme.py'), '--manifest', str(path)]
            result = subprocess.run(command + ['--check'], text=True, capture_output=True)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(json.loads(result.stdout)['unresolved_conditions'], ['has_costs'])
            result = subprocess.run(command + ['--output', str(output)], text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            original = output.read_text()
            result = subprocess.run(command + ['--output', str(output)], text=True, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(output.read_text(), original)

    def test_cli_invalid_facts_do_not_create_partial_output(self):
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            path, output = directory / 'plan.json', directory / 'out.md'
            plan = fixture()
            del plan['sections'][0]['facts']['NAME']
            path.write_text(json.dumps(plan), encoding='utf-8')
            result = subprocess.run([sys.executable, str(SKILL / 'scripts/compose_readme.py'),
                '--manifest', str(path), '--output', str(output)], text=True, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(output.exists())


if __name__ == '__main__':
    unittest.main()
