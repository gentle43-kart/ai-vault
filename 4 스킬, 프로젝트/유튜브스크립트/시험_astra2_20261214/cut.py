import av, glob, numpy as np
from PIL import Image, ImageDraw
SRC = glob.glob(r"J:/Antigravity-Workspace/inbox/12_JTBC*.mp4")[0]
CLIPS = [("C1", 58, 92), ("C2", 115, 165), ("C3", 235, 280), ("C4", 305, 400)]
for name, a, b in CLIPS:
    ic = av.open(SRC); vi = ic.streams.video[0]; ai = ic.streams.audio[0]
    ic.seek(int((a - 3) * 1e6))
    oc = av.open(f"../run/{name}.mp4", "w")
    vo = oc.add_stream("libx264", rate=vi.average_rate); vo.width, vo.height, vo.pix_fmt = vi.codec_context.width, vi.codec_context.height, "yuv420p"; vo.options = {"crf": "20"}
    ao = oc.add_stream("aac", rate=48000); ao.layout = "stereo"
    rs = av.AudioResampler(format="fltp", layout="stereo", rate=48000)
    thumbs, nxt, cuts, prev = [], a, [], None; n_a = 0
    for pk in ic.demux(vi, ai):
        for fr in pk.decode():
            if fr.time is None or fr.time < a or fr.time >= b: continue
            if isinstance(fr, av.VideoFrame):
                g = fr.to_ndarray(format="gray")[::12, ::12].astype(np.int16)
                if prev is not None and np.abs(g - prev).mean() > 30: cuts.append(round(fr.time, 2))
                prev = g
                if fr.time >= nxt: thumbs.append((fr.time, fr.to_image().resize((320, 180)))); nxt += 1
                nf = av.VideoFrame.from_ndarray(fr.to_ndarray(format="yuv420p"), format="yuv420p"); nf.pts = None
                for p in vo.encode(nf): oc.mux(p)
            else:
                for r in rs.resample(fr):
                    r.pts = n_a; n_a += r.samples
                    for p in ao.encode(r): oc.mux(p)
        if pk.stream is vi and pk.pts is not None and float(pk.pts * vi.time_base) > b + 1: break
    for p in vo.encode(): oc.mux(p)
    for p in ao.encode(): oc.mux(p)
    oc.close(); ic.close()
    cols = 8; rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (320 * cols, 194 * rows), "black"); d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(thumbs):
        x, y = 320 * (i % cols), 194 * (i // cols); sheet.paste(im, (x, y + 14)); d.text((x + 3, y), f"{int(t//60):02d}:{t%60:05.2f}", fill="yellow")
    sheet.save(f"sheet_{name}.jpg", quality=80)
    print(name, a, b, "cuts", cuts)
