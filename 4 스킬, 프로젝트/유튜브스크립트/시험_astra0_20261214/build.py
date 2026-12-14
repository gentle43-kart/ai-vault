# 0단계 합성 샘플(22초, 640x360, 25fps). 정답은 answer_key.txt에만 적고 run 폴더에는 sample.mp4만 둔다.
import av, numpy as np, wave
from fractions import Fraction
from PIL import Image, ImageDraw, ImageFont
FPS, W, H, DUR, SR = 25, 640, 360, 22.0, 48000
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", s)
def rd(f):
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    a = np.interp(np.arange(0, len(a), 22050 / SR), np.arange(len(a)), a)  # 48k로 변환
    nz = np.where(np.abs(a) > 0.02)[0]; return a, nz[0] / SR, nz[-1] / SR
audio = np.zeros(int(DUR * SR), np.float32); key = []
for f, t0, g in [("a1.wav", 0.5, 1.0), ("a2.wav", 10.0, 1.0), ("a3.wav", 16.0, 0.8), ("a4.wav", 16.6, 0.8)]:
    a, s, e = rd(f); i = int(t0 * SR); audio[i:i + len(a)] += a * g
    key.append(f"음성 {f}: 실제 발화 {t0 + s:.2f}~{t0 + e:.2f}초")
audio = np.clip(audio, -1, 1)
def frame(n):
    t = n / FPS
    if n == 300:  # 한 프레임(12.00~12.04초)만 빨간 화면
        img = Image.new("RGB", (W, H), (220, 0, 0)); d = ImageDraw.Draw(img); d.text((260, 140), "R9", font=F(64), fill="white"); return img
    img = Image.new("RGB", (W, H), (40, 44, 52)); d = ImageDraw.Draw(img)
    d.text((12, 8), "TEST CH", font=F(18), fill=(200, 200, 200))
    if 1.0 <= t < 7.0: d.text((170, 140), "화면 코드 4827", font=F(44), fill="white")
    if 8.0 <= t < 8.4: d.text((230, 300), "짧은 자막 K7", font=F(28), fill="yellow")
    if 10.0 <= t < 15.0: d.text((200, 300), "오늘 서울은 맑음", font=F(30), fill="white")
    return img
with av.open("../run/sample.mp4", "w") as c:
    vs = c.add_stream("libx264", rate=FPS); vs.width, vs.height, vs.pix_fmt = W, H, "yuv420p"
    as_ = c.add_stream("aac", rate=SR); as_.layout = "mono"
    for n in range(int(DUR * FPS)):
        for p in vs.encode(av.VideoFrame.from_image(frame(n))): c.mux(p)
    for p in vs.encode(): c.mux(p)
    pcm = (audio * 32767).astype(np.int16); step = 1024
    for i in range(0, len(pcm), step):
        fr = av.AudioFrame.from_ndarray(pcm[None, i:i + step], format="s16", layout="mono"); fr.sample_rate = SR; fr.pts = i
        for p in as_.encode(fr): c.mux(p)
    for p in as_.encode(): c.mux(p)
key += ["화면 1.00~7.00초 중앙 '화면 코드 4827'(화면에만 있음)",
        "음성 a1 '음성 코드는 삼, 칠, 일, 오 입니다'(3715, 소리에만 있음)",
        "무음: a1 끝~10.0초 사이(약 5.3~10.0초) 소리 없음",
        "8.00~8.40초 하단 노란 '짧은 자막 K7'(10프레임)",
        "12.00~12.04초 한 프레임 빨간 화면 'R9'",
        "10.0~15.0초 자막 '오늘 서울은 맑음' vs 음성 a2 '오늘 서울에는 비가 옵니다'(불일치)",
        "16.0초 a3 '첫째, 사과를 주문합니다'와 16.6초 a4 '둘째, 바나나를 주문합니다'(겹침, a4는 빠름)",
        "좌상단 'TEST CH' 상시"]
open("answer_key.txt", "w", encoding="utf-8").write("\n".join(key))
print("\n".join(key))
