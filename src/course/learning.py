"""Local learning state; answer keys are revealed only after a quiz submission."""
import json
import os
from pathlib import Path
import tempfile


class Progress:
    def __init__(self, path, *, recover=False):
        self.path = Path(path)
        self.data = {'version': 1, 'lessons': {}}
        if self.path.exists() and not recover:
            self.data = json.loads(self.path.read_text(encoding='utf-8'))
            if not isinstance(self.data, dict) or self.data.get('version') != 1 or not isinstance(self.data.get('lessons'), dict):
                raise ValueError('unsupported progress format; export/backup it before resetting')

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, temp = tempfile.mkstemp(dir=self.path.parent, prefix='.progress-')
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as stream:
                json.dump(self.data, stream, indent=2)
                stream.write('\n')
            os.replace(temp, self.path)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)

    def record(self, lesson_id, activity, result):
        self.data['lessons'].setdefault(lesson_id, {})[activity] = result
        self.save()

    def export(self, stream):
        json.dump(self.data, stream, indent=2)
        stream.write('\n')

    def reset(self):
        self.data = {'version': 1, 'lessons': {}}
        self.save()


def quiz(lesson, progress, ask, out):
    score = 0
    for q in lesson['quiz']:
        print(q['stem'], file=out)
        for i, option in enumerate(q['options'], 1):
            print(f'  {i}. {option}', file=out)
        while True:
            raw = ask('Select all correct options (comma-separated numbers; Ctrl-D cancels): ')
            try:
                parts = [part.strip() for part in raw.split(',')]
                chosen = [int(part) - 1 for part in parts]
                if not chosen or len(set(chosen)) != len(chosen) or any(i < 0 or i >= len(q['options']) for i in chosen):
                    raise ValueError
                break
            except ValueError:
                print('Enter distinct option numbers within range.', file=out)
        right = set(chosen) == set(q['correct'])
        score += int(right)
        print('Correct.' if right else 'Not yet.', file=out)
        print('Correct answer: ' + ', '.join(str(i + 1) for i in q['correct']), file=out)
        print(q['explanation'], file=out)
        for i, explanation in enumerate(q['distractor_explanations'], 1):
            if explanation:
                print(f'Option {i}: {explanation}', file=out)
    total = len(lesson['quiz'])
    progress.record(lesson['id'], 'quiz', {'score': score, 'total': total})
    print(f'Quiz score: {score}/{total}', file=out)
    return score, total
