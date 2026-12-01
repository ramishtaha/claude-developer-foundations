#!/usr/bin/env python3
"""Describe quiz-answer position/length tells; never mutate authored questions."""
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from course.content import load_lessons


def summarize(lessons):
    questions = [question for lesson in lessons for question in lesson['quiz']]
    positions, by_size, sets = Counter(), {}, Counter()
    longest, margin = 0, 0
    for question in questions:
        size = len(question['options'])
        counts = by_size.setdefault(str(size), Counter())
        for index in question['correct']:
            positions[str(index)] += 1
            counts[str(index)] += 1
        sets[','.join(map(str, sorted(question['correct'])))] += 1
        lengths = [len(option) for option in question['options']]
        ranking = sorted(range(size), key=lambda i: lengths[i], reverse=True)
        if lengths[ranking[0]] > lengths[ranking[1]] and ranking[0] in question['correct']:
            longest += 1
            if lengths[ranking[0]] - lengths[ranking[1]] >= 10:
                margin += 1
    return {'lessons': len(lessons), 'questions': len(questions),
            'single_select': sum(len(question['correct']) == 1 for question in questions),
            'multi_select': sum(len(question['correct']) > 1 for question in questions),
            'correct_index_counts': dict(sorted(positions.items())),
            'correct_index_counts_by_option_count': {key: dict(sorted(value.items())) for key, value in sorted(by_size.items())},
            'correct_sets': dict(sorted(sets.items())),
            'correct_uniquely_longest': longest, 'correct_uniquely_longest_by_10_chars': margin,
            'index_base': 'zero-based; multi-select contributes one count per correct option',
            'interpretation': 'Descriptive indicators only: balanced positions do not establish question quality, and option length is not proof of answer leakage.'}


def main():
    print(json.dumps(summarize(load_lessons(ROOT)), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
