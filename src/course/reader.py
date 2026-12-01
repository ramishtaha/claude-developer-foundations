"""Build a static, dependency-free reader. All authored strings become text nodes."""
import json
from pathlib import Path
import shutil
from .content import LAB_IDS
from .labs import run_lab


def build_reader(lessons, output, assets):
    output, assets = Path(output), Path(assets)
    output.mkdir(parents=True, exist_ok=True)
    for name in ('index.html', 'markdown.js', 'progress.js', 'app.js', 'style.css'):
        shutil.copyfile(assets / name, output / name)
    data = {'version': 1, 'lessons': lessons,
            'fixtures': {lab: {variant: run_lab(lab, variant) for variant in ('baseline', 'perturbed')}
                         for lab in LAB_IDS}}
    (output / 'course.json').write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')
