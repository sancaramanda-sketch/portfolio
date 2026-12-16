import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1], sys.argv[2]
img = np.array(Image.open(src).convert('RGB')).astype(np.float32) / 255
H, W, _ = img.shape
r, g, b = img[..., 0], img[..., 1], img[..., 2]
# --- sky mask: blue-ish or very bright, connected to top, upper part of frame
hsv = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
lum = img.mean(2)
skyish = ((b > r + 0.06) & (b > 0.55)) | ((lum > 0.82) & (np.abs(r - b) < 0.12))
skyish[int(H * 0.72):] = False
m = skyish.astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
keep = np.zeros_like(m)
for i in range(1, n):
    x, y, w, h, a = st[i]
    if y <= 5 or a > 30000:
        keep[lab == i] = 1
keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
sky = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 2.5)[..., None]
# --- night grade for the scene
gray = img.mean(2, keepdims=True)
desat = img * 0.55 + gray * 0.45
night = np.power(desat, 1.35) * np.array([0.20, 0.25, 0.42])
# --- night sky gradient
yy = np.linspace(0, 1, H)[:, None, None]
top, bot = np.array([0.02, 0.03, 0.09]), np.array([0.09, 0.12, 0.24])
skyc = top + (bot - top) * np.clip(yy / 0.65, 0, 1)
skyc = skyc + np.random.default_rng(1).normal(0, 0.006, (H, W, 1))
res = night * (1 - sky) + np.broadcast_to(skyc, img.shape) * sky
# --- emissive lights: tail lights / traffic lights / headlights
red = (r > 0.55) & (g < 0.35) & (b < 0.35)
grn = (g > 0.5) & (r < 0.35) & (b < 0.5) & (g > b + 0.1)
whl = (lum > 0.9) & (sky[..., 0] < 0.2)
whl[:int(H * 0.76)] = False
nn, ll, ss, _ = cv2.connectedComponentsWithStats(whl.astype(np.uint8), 8)
small = np.zeros(nn, bool); small[1:] = ss[1:, 4] < 250
whl = small[ll]
emis = np.zeros_like(img)
emis[red] = [1.0, 0.18, 0.12]
emis[grn] = [0.2, 1.0, 0.5]
emis[whl] = [1.0, 0.93, 0.8]
glow = cv2.GaussianBlur(emis, (0, 0), 9) * 2.2 + cv2.GaussianBlur(emis, (0, 0), 2.5) * 0.9
res = res + glow
# --- warm street-light pools on the road
for (cx, cy, rad, s) in [(0.06 * W, 0.86 * H, 0.35 * W, 0.10), (0.62 * W, 0.80 * H, 0.30 * W, 0.08), (0.93 * W, 0.86 * H, 0.25 * W, 0.07)]:
    X, Y = np.meshgrid(np.arange(W), np.arange(H))
    d = np.exp(-(((X - cx) / rad) ** 2 + ((Y - cy) / (rad * 0.45)) ** 2))
    res = res + d[..., None] * np.array([1.0, 0.62, 0.28]) * s * (1 - sky)
# --- screen: original poster warped into the panel + bloom
poster = np.array(Image.open(sys.argv[3]).convert('RGB')).astype(np.float32) / 255
CW, CH = 650, 1000
ph0, pw0 = poster.shape[:2]
cx = int(pw0 * 0.04)
canvas = cv2.resize(poster[:, cx:pw0 - cx], (CW, CH), interpolation=cv2.INTER_AREA)
quad = np.float32([[797, 151], [1183, 151], [1198, 758], [781, 758]])
M = cv2.getPerspectiveTransform(np.float32([[0, 0], [CW, 0], [CW, CH], [0, CH]]), quad)
warp = cv2.warpPerspective(canvas, M, (W, H), flags=cv2.INTER_LANCZOS4)
msk = cv2.warpPerspective(np.ones((CH, CW), np.float32), M, (W, H))
msk = cv2.GaussianBlur(msk, (0, 0), 0.8)[..., None]
lit = warp * 1.05
res = res * (1 - msk) + lit * msk
light = lit * msk
res = res + cv2.GaussianBlur(light, (0, 0), 40) * 0.45 + cv2.GaussianBlur(light, (0, 0), 12) * 0.25
# --- clock panel: dark display with 03:00
cx0, cy0, cx1, cy1 = 768, 796, 1196, 962
pan = res[cy0:cy1, cx0:cx1]
psky = sky[cy0:cy1, cx0:cx1]
dark = np.array([0.018, 0.018, 0.022]) + np.random.default_rng(2).normal(0, 0.004, pan.shape)
inner = np.zeros(pan.shape[:2], np.float32); inner[30:-8, 12:-8] = 1
inner = cv2.GaussianBlur(inner, (0, 0), 2)[..., None] * (1 - psky)
res[cy0:cy1, cx0:cx1] = pan * (1 - inner) + dark * inner
im = Image.fromarray((np.clip(res, 0, 1) * 255).astype(np.uint8))
lay = Image.new('L', im.size, 0); d = ImageDraw.Draw(lay)
f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', 86)
bb = d.textbbox((0, 0), '03:00', font=f)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
d.text((952 - tw / 2 - bb[0], 850 - bb[1]), '03:00', font=f, fill=255)
f2 = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', 15)
bb = d.textbbox((0, 0), 'AR', font=f2); d.text((1128 - (bb[2] - bb[0]) / 2 - bb[0], 834 - bb[1]), 'AR', font=f2, fill=255)
for k, ch in enumerate('BOA'):
    bb = d.textbbox((0, 0), ch, font=f2); d.text((1098 - (bb[2] - bb[0]) / 2 - bb[0], 858 + k * 23 - bb[1]), ch, font=f2, fill=255)
txt = np.array(lay).astype(np.float32)[..., None] / 255
base = np.array(im).astype(np.float32) / 255
col = np.array([0.97, 0.94, 0.96])
base = base * (1 - txt) + col * txt
base = base + cv2.GaussianBlur(txt * col, (0, 0), 6) * 0.6
# green air-quality bar from original, lit
gb = img[852:928, 1112:1146]; base[852:928, 1112:1146] = gb * 1.1
base = base + cv2.GaussianBlur(np.pad(np.zeros((1,1,3)),0) if False else np.zeros_like(base), (0,0), 1)
Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).save(out)
