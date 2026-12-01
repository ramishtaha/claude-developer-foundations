#!/usr/bin/env python3
"""Credential-free checks. Default is release-strict; --allow-empty is explicit."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def safety_scan(root):
    errors = []
    python_files = list((Path(root) / 'src').rglob('*.py')) + list((Path(root) / 'workbench').rglob('*.py'))
    for path in python_files:
        tree = ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, 'attr', '')
            if name in ('eval', 'exec', 'system'):
                errors.append(f'{path}:{node.lineno}: forbidden execution primitive {name}')
            if any(keyword.arg == 'shell' and isinstance(keyword.value, ast.Constant) and keyword.value.value is True for keyword in node.keywords):
                errors.append(f'{path}:{node.lineno}: shell=True forbidden')
    # High-confidence token shapes only; never print a matched value.
    secret = re.compile(r'(?:sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9_-]{32,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)')
    excluded = {'.git', '.venv', 'venv', '__pycache__', 'site', 'build', 'dist', 'node_modules'}
    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [name for name in dirs if name not in excluded and not (Path(directory) / name).is_symlink()]
        for filename in files:
            path = Path(directory) / filename
            if path.is_symlink():
                continue
            if path.suffix in ('.py', '.js', '.html', '.json', '.yml', '.yaml', '.md', '.css', '.toml', '.txt') or path.name in ('LICENSE', '.gitignore'):
                if secret.search(path.read_text(encoding='utf-8')):
                    errors.append(f'{path}: possible credential material (redacted)')
    return errors


def main_lab_errors(lessons):
    errors = []
    for lesson in lessons:
        steps = '\n'.join(lesson['lab']['steps'])
        commands = [f'python -m workbench lab {lesson["id"]} --variant {variant}' for variant in ('baseline', 'perturbed')]
        if not all(command in steps for command in commands):
            errors.append(f'{lesson["id"]}: main lab.steps must link both specialized workbench variants; supplemental browser checks are not the main lab')
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allow-empty', action='store_true', help='foundation-only; never release with an empty course')
    args = parser.parse_args(argv)
    env = dict(os.environ)
    env['PYTHONPATH'] = str(ROOT / 'src')
    suites = ['tests']
    if (ROOT / 'workbench' / 'tests').is_dir():
        suites.append('workbench/tests')
    elif not args.allow_empty:
        print('Strict checks require workbench/tests; integration is incomplete.', file=sys.stderr)
        return 1
    for suite in suites:
        result = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', suite, '-v'], cwd=ROOT, env=env, check=False)
        if result.returncode:
            return result.returncode
    import shutil
    if shutil.which('node'):
        for path in sorted((ROOT / 'web').glob('*.js')):
            subprocess.run(['node', '--check', str(path)], check=True)
        for path in sorted((ROOT / 'tests').glob('*.test.js')):
            subprocess.run(['node', str(path)], check=True)
    else:
        print('Node unavailable: JavaScript checks skipped locally; mandatory in CI.', file=sys.stderr)
    errors = safety_scan(ROOT)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    sys.path.insert(0, str(ROOT / 'src'))
    from course.content import load_lessons, ContentError
    from course.reader import build_reader
    try:
        lessons = load_lessons(ROOT, allow_empty=args.allow_empty)
        linkage_errors = main_lab_errors(lessons)
        if linkage_errors:
            raise ContentError('\n'.join(linkage_errors))
        from export_chapters import sync
        stale_exports = sync(lessons, ROOT / 'docs', write=False)
        if stale_exports:
            raise ContentError('Generated Markdown exports stale: ' + ', '.join(stale_exports) + '; run python scripts/export_chapters.py --write')
        build_reader(lessons, ROOT / 'site', ROOT / 'web')
    except (ContentError, OSError) as exc:
        print(f'Check failed: {exc}', file=sys.stderr)
        return 1
    report = {'python': sys.version.split()[0], 'lessons': len(lessons), 'security_scan': 'passed',
              'mode': 'foundation-allow-empty' if args.allow_empty else 'strict', 'live_requests': 0,
              'reader': 'site/index.html'}
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
