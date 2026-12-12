import json
from pathlib import Path
from collections import defaultdict

def analyze(case, window=10):
    groups = defaultdict(list)
    for event in case['events']:
        groups[event[case['key']]].append(event)
    findings = []
    for entity, events in sorted(groups.items()):
        events = sorted(events, key=lambda e: e['minute'])
        for start in range(len(events)):
            matched = []
            for e in events[start:]:
                if e['minute'] - events[start]['minute'] > window:
                    break
                if e[case['field']] == case['pattern'][len(matched)]:
                    matched.append(e)
                    if len(matched) == len(case['pattern']):
                        findings.append({'entity': entity, 'minutes': [x['minute'] for x in matched]})
                        break
            else:
                continue
            if matched and len(matched) == len(case['pattern']):
                break
    return findings

def load():
    return json.loads(Path(__file__).with_name('cases.json').read_text())

if __name__ == '__main__':
    print(json.dumps({c['id']: analyze(c) for c in load()}, indent=2))
