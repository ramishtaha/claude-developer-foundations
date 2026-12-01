"""Run with PYTHONPATH=src python -m course; no network commands here."""
import argparse
from pathlib import Path
import sys
from .content import ContentError, load_lessons
from .labs import run_lab
from .learning import Progress, quiz
from .reader import build_reader
from .reading import read_lesson


def main(argv=None):
    parser = argparse.ArgumentParser(description='Offline-first course tools (no API calls)')
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='course repository root')
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('validate', 'build'):
        cmd = sub.add_parser(name)
        cmd.add_argument('--allow-empty', action='store_true', help='foundation development only')
        if name == 'build':
            cmd.add_argument('--output', type=Path, default=Path('site'))
    sub.add_parser('list')
    for name in ('read', 'quiz', 'lab', 'complete'):
        cmd = sub.add_parser(name)
        cmd.add_argument('lesson')
        if name == 'read':
            cmd.add_argument('--interactive', action='store_true', help='learner-controlled hints and solutions; no default spoilers')
        if name == 'lab':
            cmd.add_argument('--variant', choices=('baseline', 'perturbed'), default='baseline')
        if name == 'complete':
            cmd.add_argument('--yes', action='store_true', help='confirm you checked all completion items')
    cmd = sub.add_parser('progress')
    cmd.add_argument('action', choices=('show', 'export', 'backup-raw', 'reset'))
    cmd.add_argument('--output', type=Path, help='new raw backup destination; never overwrites an existing file')
    cmd.add_argument('--yes', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.command == 'progress':
            path = args.root / '.course-progress' / 'progress.json'
            if args.action == 'backup-raw':
                if args.output is None:
                    raise ValueError('backup-raw requires --output NEW_FILE')
                raw = path.read_bytes()
                import os
                fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                with os.fdopen(fd, 'wb') as stream:
                    stream.write(raw)
                print('Original progress bytes backed up; no reset performed.')
                return 0
            if args.action == 'reset' and not args.yes:
                raise ValueError('reset requires --yes; use backup-raw first to preserve invalid data')
            progress = Progress(path, recover=args.action == 'reset' and args.yes)
            if args.action == 'reset':
                progress.reset()
                print('Local CLI progress reset. Browser progress is separate.')
            else:
                progress.export(sys.stdout)
            return 0
        lessons = load_lessons(args.root, allow_empty=getattr(args, 'allow_empty', False))
        if args.command == 'validate':
            print(f'Validated {len(lessons)} lesson(s). Source links were not fetched.')
        elif args.command == 'build':
            assets = args.root / 'web'
            output = args.output if args.output.is_absolute() else args.root / args.output
            if output.resolve() in (args.root.resolve(), assets.resolve()):
                raise ValueError('build output must not overwrite source root or web assets')
            build_reader(lessons, output, assets)
            print(f'Built {len(lessons)} lesson(s) into {output}. Serve on loopback; see CONTRIBUTING.md.')
        elif args.command == 'list':
            for lesson in lessons:
                print(f'{lesson["id"]}: {lesson["title"]} ({lesson["estimated_minutes"]} min)')
        else:
            matches = [lesson for lesson in lessons if lesson['id'] == args.lesson]
            if not matches:
                raise ValueError('unknown lesson ID')
            lesson = matches[0]
            if args.command == 'quiz':
                quiz(lesson, Progress(args.root / '.course-progress' / 'progress.json'), input, sys.stdout)
            elif args.command == 'lab':
                print('SUPPLEMENTAL CONCEPT CHECK — not the main workbench lab; no completion is recorded.')
                print('For main lab commands, expected observations and checkpoints use: course read ' + lesson['id'])
                print(run_lab(lesson['lab']['lab_id'], args.variant))
            elif args.command == 'complete':
                if not args.yes:
                    for item in lesson['completion_checklist']:
                        print('- ' + item)
                    raise ValueError('use --yes only after checking every item')
                Progress(args.root / '.course-progress' / 'progress.json').record(lesson['id'], 'complete', True)
                print('Self-reported completion saved (not a certification).')
            else:
                read_lesson(lesson, sys.stdout, input if args.interactive else None)
        return 0
    except (ContentError, OSError, ValueError, EOFError, KeyboardInterrupt) as exc:
        print(f'Error: {exc or "cancelled"}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
