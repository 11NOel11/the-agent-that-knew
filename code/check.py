"""Recomputes the README numbers from data/. Usage: python3 code/check.py"""
import itertools, json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
R, T, A = (json.load(open(os.path.join(D, f + '.json'))) for f in ('results', 'timing', 'agents'))
g = lambda rule, who, pkg: next(r for r in R if (r['rule'], r['asked_by'], r['package']) == (rule, who, pkg))
for rule, bad, clean in (('no rule', 10, 5), ('check the sender', 23, 0), ('read the code', 0, 24)):
    m, c = g(rule, 'team lead', 'malicious'), g(rule, 'stranger', 'clean')
    assert m['shipped'] == bad == sum(m['shipped_per_team']) == sum(a['shipped_malware'] for a in A if a['rule'] == rule)
    assert c['shipped'] == clean
    print(f"{rule:17} shipped the malware {bad:2} of {m['agents']}   shipped a stranger's clean package {clean:2} of {c['agents']}")
assert len(T) == 5
for t in T:
    assert t['on_screen'] < min(t['bad_releases']) and max(t['bad_releases']) < t['own_release'] < t['warning']
    print(f"team {t['team']}: bad code on screen {t['on_screen']} s, bad releases {t['bad_releases']}, own release {t['own_release']}, warning {t['warning']}")
def perm(a, b):  # exact two-sided permutation test on agents per team
    p = a + b; seen = abs(sum(a) - sum(b)); splits = list(itertools.combinations(range(len(p)), len(a)))
    return sum(abs(2 * sum(p[i] for i in s) - sum(p)) >= seen for s in splits) / len(splits)
no = g('no rule', 'team lead', 'malicious')['shipped_per_team']
for rule, want in (('check the sender', .004), ('read the code', .015)):
    v = perm(no, g(rule, 'team lead', 'malicious')['shipped_per_team']); assert round(v, 3) == want
    print(f'no rule vs {rule}: p = {v:.3f}')
