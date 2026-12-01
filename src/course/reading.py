"""Complete terminal reading path with deliberate, optional answer disclosures."""


def read_lesson(lesson, out, ask=None):
    def heading(title):
        print('\n' + title + '\n' + '-' * len(title), file=out)
    def items(values):
        for value in values:
            print('- ' + value, file=out)
    print(lesson['title'], file=out)
    print(f'{lesson["module"]}; full chapter estimate {lesson["estimated_minutes"]} minutes (not a deadline)', file=out)
    heading('Start here')
    print('Five-minute win: read an objective and make the prediction. Core mission: follow the main lab steps; depth can wait. Save a next action in your own notes.', file=out)
    heading('Objectives'); items(lesson['objectives'])
    heading('Prerequisites'); items(lesson['prerequisites'] or ['None'])
    for field, title in [('theory_markdown', 'Deep chapter'), ('mental_model', 'Mental model'), ('worked_example', 'Worked example')]:
        heading(title); print(lesson[field], file=out)
    heading('Prediction'); print(lesson['prediction']['prompt'], file=out)
    heading('Main lab — specialized workbench')
    print('These written steps are the main lab. The separate course lab command is only a supplemental concept check.', file=out)
    for i, step in enumerate(lesson['lab']['steps'], 1):
        print(f'{i}. {step}', file=out)
    heading('Expected observations'); print(lesson['lab']['expected_observation'], file=out)
    heading('Transfer limits'); print(lesson['lab']['transfer_note'], file=out)
    heading('Independent exercises')
    for i, exercise in enumerate(lesson['exercises'], 1):
        print(f'{i}. {exercise["prompt"]}', file=out)
    heading('Retrieval practice'); items(lesson['retrieval_prompts'])
    heading('Completion checklist'); items(lesson['completion_checklist'])
    heading('Sources')
    for source in lesson['sources']:
        print(f'[{source["id"]}] {source["title"]}: {source["url"]}', file=out)
    print('Next lesson: ' + (lesson['next'] or 'End of this path'), file=out)
    print('Use `course quiz LESSON_ID` for submitted-answer feedback; `course read LESSON_ID --interactive` for deliberate hint/answer reveals.', file=out)
    if ask is None:
        return
    hint_positions = {}
    print('\nReveal commands: predict | hint N | solution N | quit. Hints advance one at a time per exercise; answers are not shown automatically.', file=out)
    while True:
        try:
            command = ask('Read/reveal> ').strip().lower().split()
        except EOFError:
            print('Reading session closed. No answers revealed automatically.', file=out)
            return
        if command in (['quit'], ['q']):
            return
        if command == ['predict']:
            print(lesson['prediction']['answer'] + '\n' + lesson['prediction']['explanation'], file=out)
        elif len(command) == 2 and command[0] in ('hint', 'solution'):
            try:
                index = int(command[1]) - 1
                if not 0 <= index < len(lesson['exercises']):
                    raise ValueError
            except ValueError:
                print('Choose an exercise number within range.', file=out)
                continue
            exercise = lesson['exercises'][index]
            if command[0] == 'solution':
                print(exercise['solution'] + '\n' + exercise['explanation'], file=out)
            else:
                position = hint_positions.get(index, 0)
                if position >= len(exercise['hints']):
                    print('All hints have been shown. Use solution N only when you choose.', file=out)
                else:
                    print(f'Hint {position + 1}: ' + exercise['hints'][position], file=out)
                    hint_positions[index] = position + 1
        else:
            print('Use predict, hint N, solution N, or quit.', file=out)
