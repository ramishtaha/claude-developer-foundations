#!/usr/bin/env python3
"""Validate public provenance/design metadata, optionally private raw evidence.

This checks research artifacts, not lesson correctness or live-model behavior.
Run: python research/verify_research.py [--raw-dir PRIVATE_CACHE] [--output FILE]
"""
import argparse
import hashlib
import json
import pathlib
import re
from urllib.parse import urlsplit


def canonical_url(url):
    """Treat documentation HTML/Markdown aliases as one resource, not extra pages."""
    return re.sub(r'\.md$', '', url).rstrip('/')


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw-dir', type=pathlib.Path)
    parser.add_argument('--output', type=pathlib.Path)
    args = parser.parse_args()
    research = pathlib.Path(__file__).resolve().parent
    root = research.parent
    ledger = json.loads((research / 'ledger.json').read_text())
    manifest = json.loads((research / 'source-manifest.json').read_text())
    blueprint = json.loads((research / 'blueprint.json').read_text())
    sources = manifest['sources']
    source_ids = {source['id'] for source in sources}
    check(len(source_ids) == len(sources), 'duplicate manifest source IDs')
    by_id = {source['id']: source for source in ledger['sources']}
    check(set(by_id) == source_ids, 'ledger/manifest IDs differ')
    by_source = {source['id']: source for source in sources}
    for source in sources:
        check(source['url'].rstrip('/') == by_id[source['id']]['url'].rstrip('/'),
              'ledger URL mismatch')
        check(source['title'], 'missing title')
        check(source['accessed_date'] == '2026-12-01', 'snapshot date mismatch')
        check(source['evidence_snippets'], 'missing public evidence')
        check(source['limitations'], 'missing limitations')
        check(source['supported_objectives'], 'missing objective mapping')
        for key in ('url', 'resolved_url'):
            parsed = urlsplit(source[key])
            check(parsed.scheme == 'https' and parsed.netloc, 'invalid source URL')
        check(source['source_type'].startswith(('primary-', 'secondary-')),
              'missing source classification')
        check(source['retrieval']['status'] == 200, 'source not successfully retrieved')
        for key in ('private_raw_basename', 'private_text_basename'):
            name = source['retrieval'][key]
            check(pathlib.Path(name).name == name and name.startswith('source-'),
                  'unsafe or missing private evidence basename')
        check(all(re.fullmatch(r'[0-9a-f]{64}', source['retrieval'][key])
                  for key in ('raw_sha256', 'text_sha256')), 'invalid content hash')
        ledger_quotes = {quote['text'] for quote in by_id[source['id']]['quotes']}
        check(ledger_quotes == set(source['evidence_snippets']), 'quote mismatch')
    program_ids = {2, 3, 4, 5, 6, 7, 16, 59, 60, 61}
    doc_sources = [source for source in sources
                   if source['source_type'] == 'primary-official'
                   and source['id'] not in program_ids]
    canonical_docs = {canonical_url(source['resolved_url'])
                      for source in doc_sources}
    check(len(canonical_docs) >= 20, 'fewer than 20 substantive official docs')
    domains = blueprint['domains']
    check(len(domains) == 8, 'wrong domain count')
    check(sum(domain['weight_percent'] for domain in domains) == 100,
          'updated weights do not sum to 100')
    check(abs(sum(domain['legacy_weight_percent'] for domain in domains) - 100) < 0.001,
          'legacy weights do not sum to 100')
    tasks = [task for domain in domains for task in domain['tasks']]
    task_ids = {task['local_id'] for task in tasks}
    check(len(tasks) == len(task_ids) == 24, 'wrong updated skill count')
    check(all(task['official_blueprint_source_id'] == 4 for task in tasks),
          'wrong governing guide')
    check(all('skill_weight_percent' not in task for task in tasks),
          'invented updated skill percentages')
    modules = blueprint['proposed_modules']
    lessons = blueprint['proposed_lessons']
    lesson_ids = {lesson['id'] for lesson in lessons}
    check(len(modules) == 9 and len(lessons) == len(lesson_ids) == 27,
          'wrong proposed curriculum count')
    check(set().union(*(set(lesson['task_ids']) for lesson in lessons)) == task_ids,
          'lesson coverage incomplete or invented objective')
    check(all(task['suggested_lesson_ids'] for task in tasks), 'uncovered task')
    check(all(set(task['suggested_lesson_ids']) <= lesson_ids for task in tasks),
          'unknown lesson reference')
    check(all(set(task['supporting_source_ids']) <= source_ids for task in tasks),
          'unknown supporting source')
    target = blueprint['target']
    check(target['effective_date'] == '2026-12-07', 'wrong exam version boundary')
    check((target['item_count'], target['scored_items'], target['unscored_items'])
          == (70, 60, 10), 'wrong item counts')
    check(target['item_count'] == target['scored_items'] + target['unscored_items'],
          'item components do not add up')
    citation_counts = {}
    document_citations = {}
    for filename in ('COURSE-CONTRACT.md', 'research/EXAM-RESEARCH.md', 'research/pedagogy.md'):
        text = (root / filename).read_text()
        check('## Sources' in text, f'missing generated Sources block: {filename}')
        body, bibliography = text.split('## Sources', 1)
        cited = {int(value) for value in re.findall(r'\[(\d+)\]', body)}
        check(cited <= source_ids, f'unknown citation in {filename}')
        links = re.findall(r'^\[(\d+)\]\s+(https://\S+)', bibliography, re.M)
        listed = {int(value): url for value, url in links}
        check(len(listed) == len(links), f'duplicate bibliography IDs in {filename}')
        check(set(listed) == cited, f'bibliography/citation mismatch in {filename}')
        check(all(url.rstrip('/') == by_id[sid]['url'].rstrip('/')
                  for sid, url in listed.items()), f'bibliography URL mismatch in {filename}')
        check(all(by_source[sid]['evidence_snippets'] for sid in cited),
              f'cited source lacks evidence in {filename}')
        citation_counts[filename] = len(cited)
        document_citations[filename] = cited
    pedagogy = manifest['pedagogy_provenance']
    mapping = pedagogy['mapping']
    check(len(mapping) == pedagogy['original_bibliography_count'] == 28,
          'pedagogy source mapping incomplete')
    check(len({entry['original_local_id'] for entry in mapping}) == 28,
          'duplicate original pedagogy source ID')
    for entry in mapping:
        retrieved = by_source[entry['retrieved_source_id']]
        cited = by_source[entry['central_citation_id']]
        aliases = [retrieved['url'], retrieved['resolved_url']]
        aliases += retrieved.get('cited_url_aliases', [])
        check(entry['original_url'] in aliases, 'original pedagogy link not registered')
        check(entry['canonical_citation_url'] == cited['url'],
              'pedagogy canonical link mismatch')
        check(cited['id'] in document_citations['research/pedagogy.md'],
              'mapped pedagogy source not cited')
    pin = by_source[pedagogy['pin_source_id']]
    binding = pin['claim_binding']
    check(re.fullmatch(r'[0-9a-f]{40}', binding['commit']), 'unpinned converter revision')
    check('/' + binding['commit'] + '/' in pin['url'], 'converter URL not commit-pinned')
    check(binding['raw_sha256'] == pin['retrieval']['raw_sha256'],
          'converter claim/file hash mismatch')
    check(binding['code_lines'] == [121, 134], 'unexpected converter excerpt lines')
    check(len(pin['evidence_snippets']) == 1, 'ambiguous converter excerpt binding')
    check(hashlib.sha256(pin['evidence_snippets'][0].encode()).hexdigest()
          == binding['code_excerpt_sha256'], 'converter snippet hash mismatch')
    moving = by_source[80]
    check(moving['retrieval']['raw_sha256'] == pin['retrieval']['raw_sha256'],
          'moving and pinned converter snapshot bytes differ')
    for filename in ('COURSE-CONTRACT.md', 'research/pedagogy.md'):
        body = (root / filename).read_text().split('## Sources')[0]
        check(binding['commit'] in body and binding['raw_sha256'] in body,
              f'converter claim not revision/hash bounded in {filename}')
        check(pin['id'] in document_citations[filename], f'pin not cited in {filename}')
    # Sidecar evidence must remain in lockstep with the central manifest.
    snippets = [json.loads(line) for line in
                (research / 'evidence/snippets.jsonl').read_text().splitlines() if line]
    retrievals = json.loads((research / 'evidence/retrievals.json').read_text())
    check({s['source_id'] for s in snippets} == source_ids, 'snippet sidecar incomplete')
    check({s['source_id'] for s in retrievals} == source_ids, 'retrieval sidecar incomplete')
    check(len(snippets) == len(retrievals) == len(sources), 'duplicate evidence sidecar IDs')
    for item in snippets:
        source = by_source[item['source_id']]
        check(item['snippets'] == source['evidence_snippets'] and item['url'] == source['url']
              and item['accessed_date'] == source['accessed_date'], 'snippet sidecar mismatch')
    for item in retrievals:
        source = by_source[item['source_id']]
        check(all(item[key] == value for key, value in source['retrieval'].items()),
              'retrieval sidecar mismatch')
    prohibited = [str(path.relative_to(root)) for path in research.rglob('*')
                  if path.is_file() and path.suffix.lower() in {'.pdf', '.raw', '.html'}]
    check(not prohibited, 'full raw source files entered public research directory')
    raw_checks = 0
    if args.raw_dir:
        for source in sources:
            retrieval = source['retrieval']
            raw = args.raw_dir / retrieval['private_raw_basename']
            textfile = args.raw_dir / retrieval['private_text_basename']
            check(hashlib.sha256(raw.read_bytes()).hexdigest() == retrieval['raw_sha256'],
                  f'raw bytes changed: source {source["id"]}')
            check(hashlib.sha256(textfile.read_bytes()).hexdigest() == retrieval['text_sha256'],
                  f'extracted text changed: source {source["id"]}')
            text = textfile.read_text()
            check(all(quote in text for quote in source['evidence_snippets']),
                  f'excerpt not verbatim: source {source["id"]}')
            raw_checks += 1
        guide = (args.raw_dir / 'source-004.txt').read_text()
        check(all(task['official_skill_heading'] in guide for task in tasks),
              'skill heading not in governing PDF')
        pinned_text = (args.raw_dir / pin['retrieval']['private_text_basename']).read_text()
        start, end = binding['code_lines']
        check('\n'.join(pinned_text.splitlines()[start - 1:end]) == pin['evidence_snippets'][0],
              'pinned code lines do not match claim excerpt')
    recorded_checks = research / 'evidence/audit-fix-checks.json'
    checks_summary = {'recorded': False}
    if recorded_checks.exists():
        checks = json.loads(recorded_checks.read_text())
        check(all(item['exit_code'] == 0 for item in checks['commands']),
              'recorded audit repair checks failed')
        for filename, digest in checks['tested_file_sha256'].items():
            check(hashlib.sha256((root / filename).read_bytes()).hexdigest() == digest,
                  f'recorded check evidence stale for {filename}')
        checks_summary = {'recorded': True, 'all_commands_passed': True,
                          'commands': len(checks['commands']),
                          'regression_tests_passed': checks['regression_tests_passed'],
                          'tested_file_hashes_match': True,
                          'evidence_file': 'research/evidence/audit-fix-checks.json'}
    result = {
        'status': 'PASS', 'snapshot_date': manifest['snapshot_date'],
        'registered_sources': len(sources),
        'distinct_canonical_url_resources': len({canonical_url(s['resolved_url']) for s in sources}),
        'distinct_raw_content_hashes': len({s['retrieval']['raw_sha256'] for s in sources}),
        'distinct_substantive_official_documentation_pages': len(canonical_docs),
        'distinct_primary_provider_documentation_pages': len({canonical_url(s['resolved_url'])
            for s in sources if s['source_type'] == 'primary-provider-documentation'}),
        'sources_with_public_evidence': sum(bool(source['evidence_snippets']) for source in sources),
        'domains': len(domains), 'updated_skills': len(tasks),
        'proposed_modules': len(modules), 'proposed_lessons': len(lessons),
        'uncovered_tasks': [], 'citation_counts': citation_counts,
        'raw_source_hash_and_verbatim_checks': raw_checks,
        'full_raw_documents_in_public_research': prohibited,
        'pedagogy_original_sources_mapped': len(mapping),
        'pedagogy_sources_reused': sum(entry['reuse_existing_snapshot'] for entry in mapping),
        'pedagogy_sources_newly_retrieved': sum(not entry['reuse_existing_snapshot'] for entry in mapping),
        'converter_pin': {'source_id': pin['id'], 'commit': binding['commit'],
                          'raw_sha256': binding['raw_sha256'],
                          'excerpt_sha256': binding['code_excerpt_sha256'],
                          'lines': binding['code_lines'], 'static_only': True},
        'audit_fix_evidence': manifest['audit_fixes'],
        'recorded_audit_repair_checks': checks_summary,
        'not_verified': ['lesson implementation', 'live API/provider behavior',
                         'user exam eligibility', 'publication or repository state'],
    }
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end='')


if __name__ == '__main__':
    main()
