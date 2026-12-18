#!/usr/bin/env python3
"""Check a plan's structure and dependency/write ownership. Never executes checks."""
import argparse
import json
from pathlib import Path, PurePosixPath
import sys

def unique_strings(value, nonempty=True):
    return (isinstance(value, list) and (bool(value) or not nonempty)
            and all(isinstance(x, str) and x.strip() and x == x.strip() for x in value)
            and len(set(value)) == len(value))

def valid_path(path):
    return (not any(c in path for c in '\\:*?[]\x00')
            and not path.startswith('/') and all(p not in ('', '.', '..') for p in path.split('/')))

def validate(plan):
    if not isinstance(plan, dict) or not unique_strings(plan.get('requirements')):
        return ['requirements must be a nonempty list of unique IDs']
    tasks = plan.get('tasks')
    if not isinstance(tasks, list) or not tasks:
        return ['tasks must be a nonempty list']
    errors, by_id, covered = [], {}, set()
    requirements = set(plan['requirements'])
    for i, task in enumerate(tasks):
        if not isinstance(task, dict):
            errors.append(f'task {i}: expected object')
            continue
        tid = task.get('id')
        if not isinstance(tid, str) or not tid.strip() or tid != tid.strip() or tid in by_id:
            errors.append(f'task {i}: invalid or duplicate ID')
            continue
        by_id[tid] = task
        for key in ('owner', 'check', 'expected'):
            if not isinstance(task.get(key), str) or not task[key].strip():
                errors.append(f'{tid}: missing {key}')
        for key in ('requirements', 'depends_on', 'writes'):
            if not unique_strings(task.get(key), key == 'requirements'):
                errors.append(f'{tid}: invalid {key}')
        if unique_strings(task.get('requirements')):
            unknown = set(task['requirements']) - requirements
            if unknown:
                errors.append(f'{tid}: unknown requirements {sorted(unknown)}')
            covered.update(task['requirements'])
        if unique_strings(task.get('writes'), False):
            for path in task['writes']:
                if not valid_path(path):
                    errors.append(f'{tid}: unsafe or nonliteral write path {path!r}')
    if requirements - covered:
        errors.append(f'uncovered requirements {sorted(requirements - covered)}')
    if errors:
        return errors
    for tid, task in by_id.items():
        for dep in task['depends_on']:
            if dep not in by_id:
                errors.append(f'{tid}: missing dependency {dep}')
    if errors:
        return errors
    # Topological traversal with transitive ancestors; no recursion limit.
    pending, ancestors = set(by_id), {}
    while pending:
        ready = sorted(t for t in pending if set(by_id[t]['depends_on']) <= ancestors.keys())
        if not ready:
            return [f'dependency cycle involving or blocking {sorted(pending)}']
        for tid in ready:
            deps = by_id[tid]['depends_on']
            ancestors[tid] = set(deps).union(*(ancestors[d] for d in deps))
            pending.remove(tid)
    ids = sorted(by_id)
    for i, a in enumerate(ids):
        for b in ids[i+1:]:
            if a in ancestors[b] or b in ancestors[a]:
                continue
            for x in by_id[a]['writes']:
                for y in by_id[b]['writes']:
                    # Conservative, case-insensitive for Windows. Paths must be explicit.
                    px, py = PurePosixPath(x.casefold()), PurePosixPath(y.casefold())
                    if px == py or px in py.parents or py in px.parents:
                        errors.append(f'unordered write overlap: {a}:{x} vs {b}:{y}')
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    args = parser.parse_args()
    try:
        errors = validate(json.loads(args.plan.read_text(encoding='utf-8')))
    except (OSError, ValueError, UnicodeError) as exc:
        errors = [str(exc)]
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print('Plan structure passed; commands, paths and behavior remain unverified.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
