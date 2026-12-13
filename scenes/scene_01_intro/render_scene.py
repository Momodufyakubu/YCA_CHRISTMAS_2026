import math
import random
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DURATION = 1920, 1080, 24, 10
TOTAL = FPS * DURATION

ROOT = Path(__file__).parent
FRAMES = ROOT / "frames"
FRAMES.mkdir(exist_ok=True)

OUT = Path.home() / "YCA_CHRISTMAS_2026/exports/mp4/scene_01_intro.mp4"

random.seed(2026)

snow = [
    [random.uniform(0, W), random.uniform(0, H),
     random.uniform(1.5, 4.5), random.uniform(30, 95),
     random.uniform(0, math.tau)]
    for _ in range(150)
]

gold = [
    [random.uniform(0, W), random.uniform(0, H),
     random.uniform(1, 4), random.uniform(0, math.tau)]
    for _ in range(65)
]

font_paths = [
    "/system/fonts/Roboto-Regular.ttf",
    "/system/fonts/Roboto-Bold.ttf"
]

def font(size, bold=False):
    path = font_paths[1 if bold else 0]
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()

title_font = font(86, True)
sub_font = font(37)

def background(t):
    im = Image.new("RGB", (W, H))
    px = im.load()

    for y in range(H):
        for x in range(W):
            glow = math.exp(-(
                ((x-W/2)/850)**2 +
                ((y-360)/650)**2
            ))
            px[x,y] = (
                int(3 + 9*glow),
                int(12 + 40*glow),
                int(29 + 85*glow)
            )

    return im

def draw_star(draw, cx, cy, radius, rotation, fill):
    points = []
    for i in range(10):
        a = rotation + i*math.pi/5 - math.pi/2
        r = radius if i % 2 == 0 else radius*0.25
        points.append((
            cx + math.cos(a)*r,
            cy + math.sin(a)*r
        ))
    draw.polygon(points, fill=fill)

def make_frame(frame):
    t = frame/FPS
    im = background(t)

    # Atmospheric glow
    glow = Image.new("RGBA", (W,H))
    gd = ImageDraw.Draw(glow)
    pulse = 1 + 0.07*math.sin(t*2)
    gd.ellipse(
        (960-260*pulse, 290-260*pulse,
         960+260*pulse, 290+260*pulse),
        fill=(255,185,40,45)
    )
    glow = glow.filter(ImageFilter.GaussianBlur(95))
    im = Image.alpha_composite(im.convert("RGBA"), glow)

    draw = ImageDraw.Draw(im)

    # Digital snowfall
    for x,y,r,speed,phase in snow:
        yy = (y + speed*t) % H
        xx = (x + math.sin(t+phase)*25) % W
        alpha = int(100 + 100*(0.5+0.5*math.sin(t*2+phase)))
        draw.ellipse(
            (xx-r, yy-r, xx+r, yy+r),
            fill=(220,235,255,alpha)
        )

    # Golden floating particles
    for x,y,r,phase in gold:
        xx = (x + math.sin(t*0.7+phase)*45) % W
        yy = (y - t*13) % H
        alpha = int(90+120*(0.5+0.5*math.sin(t*2+phase)))
        draw.ellipse(
            (xx-r, yy-r, xx+r, yy+r),
            fill=(255,205,80,alpha)
        )

    # Glowing star
    cx = W//2
    cy = 300 + int(8*math.sin(t*1.5))
    pulse = 1 + 0.06*math.sin(t*3)

    draw_star(draw, cx, cy, 105*pulse, t*0.06,
              (255,205,90,255))
    draw.ellipse(
        (cx-12,cy-12,cx+12,cy+12),
        fill=(255,255,235,255)
    )

    # Animated title reveal
    def centered(text, y, f, color, alpha):
        box = draw.textbbox((0,0),text,font=f)
        tw = box[2]-box[0]
        layer = Image.new("RGBA",(W,H))
        ld = ImageDraw.Draw(layer)
        ld.text(((W-tw)//2,y),text,font=f,fill=(*color,alpha))
        im.alpha_composite(layer)

    title_alpha = int(255*max(0,min(1,(t-2)/1.4)))
    sub_alpha = int(255*max(0,min(1,(t-3.2)/1.2)))

    centered("A SEASON OF JOY", 650, title_font,
             (255,255,255), title_alpha)

    centered("A TIME TO BE GRATEFUL", 770, sub_font,
             (255,207,95), sub_alpha)

    # Cinematic fade
    fade_in = min(1,t/1.2)
    fade_out = min(1,(DURATION-t)/1.0)
    im.putalpha(int(255*fade_in*fade_out))

    return im.convert("RGB")

for frame in range(TOTAL):
    make_frame(frame).save(
        FRAMES/f"frame_{frame:04d}.jpg",
        quality=92
    )
    if frame % 24 == 0:
        print(f"Rendered {frame}/{TOTAL} frames")

subprocess.run([
    "ffmpeg","-y",
    "-framerate",str(FPS),
    "-i",str(FRAMES/"frame_%04d.jpg"),
    "-c:v","libx264",
    "-preset","ultrafast",
    "-crf","19",
    "-pix_fmt","yuv420p",
    "-movflags","+faststart",
    str(OUT)
], check=True)

print(f"\nSUCCESS: {OUT}")
