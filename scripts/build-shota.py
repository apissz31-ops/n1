"""shota/data.js 생성: scripts/shota_src/words.tsv (쇼타쌤 N1 예언 단어 50개)
실행: python3 scripts/build-shota.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = []
for l in open(f'{ROOT}/scripts/shota_src/words.tsv', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l or l.startswith('#'): continue
    no, pos, w, r, m, ex, ko = l.split('\t')
    assert w in ex or r in ex or w[:1] in ex, (no, w)
    W.append({'id': int(no), 'pos': pos, 'w': w, 'r': r, 'm': m, 'ex': ex, 'ko': ko})
assert len(W) == 50
open(f'{ROOT}/shota/data.js', 'w', encoding='utf-8').write('const WORDS=' + json.dumps(W, ensure_ascii=False) + ';\n')
print(len(W))
