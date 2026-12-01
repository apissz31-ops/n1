"""speed/data.json 생성: scripts/speed_src/speed.txt (스피드 체크북 문법 001~100)
실행: python3 scripts/build-speed.py"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G, cur = [], None
for ln in open(f'{ROOT}/scripts/speed_src/speed.txt', encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln or ln.startswith('#'): continue
    if ln.startswith('@'):
        no, pat, m = ln[1:].split('|')
        cur = {'id': f's{no}', 'no': no, 'pat': pat, 'm': m, 'conn': '', 'cmp': '', 'ex': []}
        G.append(cur)
    elif ln.startswith('conn: '): cur['conn'] = ln[6:]
    elif ln.startswith('cmp: '): cur['cmp'] = (cur['cmp'] + ' / ' if cur['cmp'] else '') + ln[5:]
    elif ln.startswith('ex: '):
        ja, b, ko = ln[4:].split('|')
        bs = b.split(';'); pos = 0
        for x in bs:
            i = ja.find(x, pos)
            if i < 0: sys.exit(f'빈칸 못 찾음: {cur["no"]} {x}')
            pos = i + len(x)
        cur['ex'].append({'ja': ja, 'b': bs, 'ko': ko})
    else: sys.exit(f'모르는 줄: {ln}')
nos = [g['no'] for g in G]
assert nos == [f'{i:03d}' for i in range(1, 101)], '번호 누락'
for g in G:
    if not g['ex']: sys.exit(f'예문 없음 {g["no"]}')
    n = int(g['no']); a = (n - 1) // 10 * 10 + 1
    g['cat'] = f'{a:03d}~{a + 9:03d}'
json.dump({'grammar': G}, open(f'{ROOT}/speed/data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'grammar {len(G)}, examples {sum(len(g["ex"]) for g in G)}')
