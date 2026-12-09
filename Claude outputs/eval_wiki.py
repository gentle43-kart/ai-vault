# -*- coding: utf-8 -*-
"""
eval_wiki.py v1.1 (2026-12-09, Claude Opus 5.5)
v1.1: 검색 평가를 로컬 MCP와 같은 전체 범위(AIVAULT_SCOPE=all)로 한다. v1.0은 mcp_server 기본값(remote)으로 불러
      classification: internal 위키 페이지가 빠졌다(Q08·Q09 놓침의 원인). 환경변수를 이미 지정했으면 그 값을 따른다.
목적: AGENTS_절차.md 6.10 평가 질문 세트. 위키·검색이 실제로 답을 찾게 하는지 잰다.
입력: 질문 파일 J:\\MCP\\ai-vault-mcp\\data\\eval\\questions.yaml(자료창고 밖. 위키에 두면 색인되어 정답이 검색된다),
      검색 서버 폴더 J:\\MCP\\ai-vault-mcp(mcp_server.search를 읽기 전용으로 부른다).
출력: <서버>\\data\\eval\\results\\{YYYY-MM-DD}_{retrieval|grade}.json, 표준출력 요약. 위키·스키마·search.db는 고치지 않는다.
사용:
  python -X utf8 eval_wiki.py --questions            답변 에이전트에게 줄 질문만 출력(정답·채점 기준은 빼고)
  python -X utf8 eval_wiki.py --retrieval            검색 평가: 질문마다 정해 둔 검색어의 상위 10개 문서에 기대 경로가 드는지(토큰 사용 없음)
  python -X utf8 eval_wiki.py --grade answers.json   답변 평가: {"Q01": "답변", ...}를 must_all·must_any·forbid로 기계 채점
채점 규칙: 비교 전에 답과 기준 문자열의 공백·쉼표를 지운다. must_all은 모두, must_any는 묶음마다 하나 이상 있어야 하고, forbid가 있으면 오답.
           기계 채점은 필요조건 검사일 뿐이다. 기준 문자열을 담고도 틀린 답, 표현이 달라 놓친 맞는 답은 Claude가 따로 판단해 보고한다(6.10).
검증값(2026-12-09 첫 실행): 질문 20개, retrieval 대상 18개(Q17 통계·Q18 함정 질문은 검색 대상 없음).
종료 코드: 0 정상 실행(점수와 무관), 1 실행 실패.
"""
import argparse, datetime, glob, json, os, sys
import yaml

SERVER = r'J:\MCP\ai-vault-mcp'
QFILE = os.path.join(SERVER, 'data', 'eval', 'questions.yaml')
OUTDIR = os.path.join(SERVER, 'data', 'eval', 'results')
TODAY = datetime.date.today().isoformat()


def norm(s):
    return str(s).replace(' ', '').replace(',', '').replace('\n', '')


def load():
    return yaml.safe_load(open(QFILE, encoding='utf-8'))['questions']


def groups(v):
    """must_any: ['a','b'](한 묶음) 또는 [['a','b'],['c']](여러 묶음)를 묶음 목록으로 바꾼다."""
    if not v:
        return []
    return [g if isinstance(g, list) else [g] for g in v] if any(isinstance(g, list) for g in v) else [v]


def previous(kind):
    fs = sorted(f for f in glob.glob(os.path.join(OUTDIR, f'*_{kind}.json')) if not os.path.basename(f).startswith(TODAY))
    return json.load(open(fs[-1], encoding='utf-8')) if fs else None


def save(kind, data):
    os.makedirs(OUTDIR, exist_ok=True)
    p = os.path.join(OUTDIR, f'{TODAY}_{kind}.json')
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return p


def retrieval(qs):
    sys.path.insert(0, SERVER)
    sys.argv = sys.argv[:1]
    os.environ.setdefault('AIVAULT_SCOPE', 'all')   # v1.1: 로컬 MCP와 같은 전체 범위
    import mcp_server   # 읽기 전용 검색 함수만 쓴다
    res = {}
    for q in qs:
        r = q.get('retrieval')
        if not r:
            continue
        out = mcp_server.search(r['query'], limit=10)
        paths = []
        for x in out['results']:
            if x['path'] not in paths:
                paths.append(x['path'])
        exp = [e.replace('\\', '/') for e in r['expect']]
        rank = next((i + 1 for i, p in enumerate(paths) if p.replace('\\', '/') in exp), None)
        res[q['id']] = dict(hit=rank is not None, rank=rank, query=r['query'], top3=paths[:3])
    hits = sum(v['hit'] for v in res.values())
    data = dict(date=TODAY, kind='retrieval', total=len(res), hits=hits, items=res)
    prev = previous('retrieval')
    if prev:
        data['prev'] = dict(date=prev['date'], hits=prev['hits'], total=prev['total'],
                            newly_missed=sorted(k for k, v in res.items() if not v['hit'] and prev['items'].get(k, {}).get('hit')))
    p = save('retrieval', data)
    print(f'검색 평가 {hits}/{len(res)} 적중(상위 10개 문서)' + (f", 직전 {prev['date']} {prev['hits']}/{prev['total']}" if prev else ''))
    for k, v in res.items():
        if not v['hit']:
            print(f"  놓침 {k}: '{v['query']}' → 상위 {v['top3']}")
    print('결과:', p)
    return data


def grade(qs, answers_path):
    ans = json.load(open(answers_path, encoding='utf-8'))
    res = {}
    for q in qs:
        a = norm(ans.get(q['id'], ''))
        miss_all = [m for m in q.get('must_all') or [] if norm(m) not in a]
        miss_any = [g for g in groups(q.get('must_any')) if not any(norm(m) in a for m in g)]
        bad = [f for f in q.get('forbid') or [] if f and norm(f) in a]
        ok = bool(a) and not miss_all and not miss_any and not bad
        res[q['id']] = dict(ok=ok, type=q['type'], answered=bool(a), missing_all=miss_all, missing_any=miss_any, forbidden=bad)
    n = sum(v['ok'] for v in res.values())
    by_type = {}
    for v in res.values():
        t = by_type.setdefault(v['type'], [0, 0])
        t[0] += v['ok']; t[1] += 1
    data = dict(date=TODAY, kind='grade', answers=os.path.abspath(answers_path), total=len(res), correct=n, by_type=by_type, items=res)
    prev = previous('grade')
    if prev:
        data['prev'] = dict(date=prev['date'], correct=prev['correct'], total=prev['total'],
                            newly_wrong=sorted(k for k, v in res.items() if not v['ok'] and prev['items'].get(k, {}).get('ok')))
    p = save('grade', data)
    print(f'답변 평가 {n}/{len(res)} (유형별 ' + ', '.join(f'{k} {a}/{b}' for k, (a, b) in sorted(by_type.items())) + ')'
          + (f", 직전 {prev['date']} {prev['correct']}/{prev['total']}" if prev else ''))
    for k, v in res.items():
        if not v['ok']:
            print(f"  오답 {k}: 빠짐 {v['missing_all'] or ''}{v['missing_any'] or ''} 금지 {v['forbidden'] or ''}{'' if v['answered'] else ' (답 없음)'}")
    print('결과:', p)
    return data


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--questions', action='store_true')
    g.add_argument('--retrieval', action='store_true')
    g.add_argument('--grade', metavar='ANSWERS_JSON')
    a = ap.parse_args()
    qs = load()
    if a.questions:
        print(json.dumps([dict(id=q['id'], question=q['question']) for q in qs], ensure_ascii=False, indent=1))
    elif a.retrieval:
        retrieval(qs)
    else:
        grade(qs, a.grade)


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        print('실행 실패:', repr(e), file=sys.stderr)
        sys.exit(1)
