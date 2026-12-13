#!/usr/bin/env python3
"""
영상·녹음의 한 구간을 Cohere Transcribe 2로 전사해 JSON으로 저장한다 (2026-12-13).

video_to_draft.py가 `-m cohere-2b`(기본)·`-m cohere-nano`일 때 자동으로 부른다. 직접 실행할 일은 거의 없다.
이 스크립트는 '80 녹음 전사'의 실행 환경과 전사 모듈을 그대로 빌려 쓴다(모델·설정을 한곳에서만 관리하기 위함).
    실행 환경: J:\\AI 작업\\80 녹음 전사\\.venv\\Scripts\\python.exe   (transformers 개발판)
    전사 모듈: J:\\AI 작업\\80 녹음 전사\\app\\transcribe.py         (CohereModel, load_model, plan, read_audio)
    모델:     J:\\huggingface (HF_HOME). 내려받지 않고 저장된 모델만 쓴다.
그 모듈의 함수 이름이나 상수(PIECE·PIECE_NEAR·PIECE_MAX)를 바꾸면 이 스크립트도 확인해야 한다.

사용법:
    <80 .venv python> -B cohere_clip.py "영상.mp4" --out 결과.json [--model cohere-2b] [--start 초] [--end 초] [--piece 10]

출력 JSON: {"model": 요청 모델, "used": 실제 모델, "fallback": 램 부족 전환 문구 또는 null,
            "piece": 조각 길이(초), "segments": [[시작초, 끝초, 문장], ...]}  (시각은 영상 전체 기준)
전사 문장은 화면에 출력하지 않는다(80 녹음 전사와 같은 원칙).

조각 길이: 80 녹음 전사는 25초 조각으로 넣는다. 그대로 쓰면 시각이 25초 단위로만 찍혀 프레임과 대사를 맞추기 어려우므로,
여기서는 기본 10초(앞뒤 3초 안의 가장 조용한 곳에서 자름, 최대 13초)로 줄인다. 조각이 짧으면 문맥이 줄어 정확도가
조금 떨어질 수 있다(2026-12-13 시험 기록은 video_to_draft_cohere_시험.md).
"""
import argparse
import json
import sys
from pathlib import Path

REC_APP = Path(r"J:\AI 작업\80 녹음 전사\app")


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    p = argparse.ArgumentParser(description="Cohere Transcribe 2 구간 전사(JSON 출력)")
    p.add_argument("source")
    p.add_argument("--out", required=True)
    p.add_argument("--model", default="cohere-2b", choices=["cohere-2b", "cohere-nano"])
    p.add_argument("--start", type=float, default=0.0)
    p.add_argument("--end", type=float, default=None)
    p.add_argument("--piece", type=float, default=10.0, help="조각 길이(초, 기본 10)")
    args = p.parse_args()

    if not (REC_APP / "transcribe.py").is_file():
        sys.exit(f"80 녹음 전사 모듈을 찾을 수 없습니다: {REC_APP}")
    sys.path.insert(0, str(REC_APP))
    import jobs
    import transcribe as tr

    # 조각 길이를 줄인다(split_piece가 실행 시점에 이 전역값을 읽는다).
    tr.PIECE = args.piece
    tr.PIECE_NEAR = max(1.0, round(args.piece * 0.3, 1))
    tr.PIECE_MAX = args.piece + tr.PIECE_NEAR

    src = Path(args.source)
    total = jobs.duration(src)
    lo = max(0.0, args.start)
    hi = min(total, args.end) if args.end else total
    if hi <= lo:
        sys.exit("구간이 비어 있습니다(--start·--end 확인).")

    model = tr.load_model(args.model)
    used = getattr(model, "name", args.model)
    if model.fallback:
        print(f"[알림] {model.fallback}")
    # 10분 단위로 나눠 읽는다(경계는 가장 조용한 곳). 80 녹음 전사와 같은 방식이다.
    edges, hard = tr.plan(hi - lo, lambda a, b: tr.read_audio(src, lo + a, lo + b))
    segs = []
    for i in range(len(edges) - 1):
        a, b = lo + edges[i], lo + edges[i + 1]
        print(f"[Cohere:{used}] {i + 1}/{len(edges) - 1} 구간 {a:.0f}~{b:.0f}초 전사 중...")
        found, _ = model.transcribe(tr.read_audio(src, a, b), language="ko")
        for s in found:
            text = " ".join(s.text.split())
            if text:
                segs.append([round(a + s.start, 2), round(a + s.end, 2), text])
    Path(args.out).write_text(json.dumps({"model": args.model, "used": used, "fallback": model.fallback,
                                          "piece": args.piece, "hard_edges": [round(lo + h, 2) for h in hard],
                                          "segments": segs}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[완료] 조각 {len(segs)}개, 약 {sum(len(t) for _, _, t in segs):,}자")


if __name__ == "__main__":
    main()
