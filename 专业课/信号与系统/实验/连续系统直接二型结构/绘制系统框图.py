"""绘制连续系统的整体框图和直接二型结构。

运行：python 绘制系统框图.py
SVG 使用 Python 标准库生成；安装 Pillow 后同时生成高清 PNG。
所有文件保存到脚本所在目录，与运行时的工作目录无关。
"""

from pathlib import Path
from html import escape
from math import atan2, cos, sin


# H(s) = (B1*s + B2) / (s**2 + A1*s + A2)
# 这是二阶、严格真有理系统的直接二型结构，直通系数 B0 = 0。
A1, A2 = 3, 2
B1, B2 = 1, 3
OUTPUT_DIR = Path(__file__).resolve().parent
INK = "#172b3a"
ACCENT = "#155e8a"
FONT_FAMILY = "Microsoft YaHei, SimHei, Noto Sans CJK SC, sans-serif"


def signed_term(coefficient, variable=""):
    """在已有表达式后追加带符号的一项。"""
    if coefficient == 0:
        return ""
    magnitude = abs(coefficient)
    value = "" if magnitude == 1 and variable else str(magnitude)
    return f" {'+' if coefficient > 0 else '−'} {value}{variable}"


def numerator():
    first = "s" if B1 == 1 else f"{B1}s"
    return first + signed_term(B2)


def denominator():
    return "s²" + signed_term(A1, "s") + signed_term(A2)


class Scene:
    """同一套绘图指令同时输出 SVG 和 PNG，避免两种图不一致。"""

    def __init__(self, width, height):
        self.width, self.height = width, height
        self.items = []

    def text(self, x, y, text, size=26, anchor="middle", color=INK, bold=False):
        self.items.append(dict(kind="text", x=x, y=y, text=text, size=size,
                               anchor=anchor, color=color, bold=bold))

    def rect(self, x, y, width, height, fill="white"):
        self.items.append(dict(kind="rect", x=x, y=y, width=width, height=height,
                               fill=fill))

    def circle(self, x, y, radius, fill="white"):
        self.items.append(dict(kind="circle", x=x, y=y, radius=radius, fill=fill))

    def wire(self, points, arrow=True):
        self.items.append(dict(kind="line", points=points))
        if arrow:
            end_x, end_y = points[-1]
            start_x, start_y = points[-2]
            angle = atan2(end_y - start_y, end_x - start_x)
            base_x, base_y = end_x - 14 * cos(angle), end_y - 14 * sin(angle)
            triangle = [(end_x, end_y),
                        (base_x + 6 * sin(angle), base_y - 6 * cos(angle)),
                        (base_x - 6 * sin(angle), base_y + 6 * cos(angle))]
            self.items.append(dict(kind="polygon", points=triangle))

    def block(self, x, y, width, height, label):
        self.rect(x, y, width, height)
        self.text(x + width / 2, y + height / 2, label, size=29)

    def summer(self, x, y):
        self.circle(x, y, 28)
        self.text(x, y, "Σ", size=32)

    def node(self, x, y):
        self.circle(x, y, 5, fill=INK)

    def extend(self, other, dy):
        for item in other.items:
            shifted = dict(item)
            if "y" in item:
                shifted["y"] = item["y"] + dy
            if "points" in item:
                shifted["points"] = [(x, y + dy) for x, y in item["points"]]
            self.items.append(shifted)

    def save_svg(self, path):
        rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" '
                f'height="{self.height}" viewBox="0 0 {self.width} {self.height}">',
                '<rect width="100%" height="100%" fill="white"/>']
        for item in self.items:
            kind = item["kind"]
            if kind == "text":
                weight = "bold" if item["bold"] else "normal"
                rows.append(f'<text x="{item["x"]}" y="{item["y"]}" '
                            f'font-family="{FONT_FAMILY}" font-size="{item["size"]}" '
                            f'font-weight="{weight}" text-anchor="{item["anchor"]}" '
                            f'dominant-baseline="central" fill="{item["color"]}">'
                            f'{escape(item["text"])}</text>')
            elif kind == "rect":
                rows.append(f'<rect x="{item["x"]}" y="{item["y"]}" '
                            f'width="{item["width"]}" height="{item["height"]}" '
                            f'fill="{item["fill"]}" stroke="{INK}" stroke-width="2.5"/>')
            elif kind == "circle":
                rows.append(f'<circle cx="{item["x"]}" cy="{item["y"]}" '
                            f'r="{item["radius"]}" fill="{item["fill"]}" '
                            f'stroke="{INK}" stroke-width="2.5"/>')
            else:
                points = " ".join(f"{x},{y}" for x, y in item["points"])
                if kind == "line":
                    rows.append(f'<polyline points="{points}" fill="none" '
                                f'stroke="{INK}" stroke-width="2.5" '
                                'stroke-linejoin="round"/>')
                else:
                    rows.append(f'<polygon points="{points}" fill="{INK}"/>')
        rows.append("</svg>")
        path.write_text("\n".join(rows), encoding="utf-8")

    def save_png(self, path, scale=2):
        from PIL import Image, ImageDraw, ImageFont

        image = Image.new("RGB", (self.width * scale, self.height * scale), "white")
        draw = ImageDraw.Draw(image)
        font_cache = {}

        def font(size, bold):
            key = (size, bold)
            if key not in font_cache:
                candidates = [
                    "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
                    "C:/Windows/Fonts/simhei.ttf",
                    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
                    "/System/Library/Fonts/PingFang.ttc",
                ]
                for candidate in candidates:
                    if Path(candidate).exists():
                        font_cache[key] = ImageFont.truetype(candidate, size * scale)
                        break
                else:
                    raise RuntimeError("未找到中文字体，请在 font() 的 candidates 中添加字体路径。")
            return font_cache[key]

        for item in self.items:
            kind = item["kind"]
            if kind == "text":
                anchor = {"middle": "mm", "start": "lm", "end": "rm"}[item["anchor"]]
                draw.text((item["x"] * scale, item["y"] * scale), item["text"],
                          font=font(item["size"], item["bold"]),
                          fill=item["color"], anchor=anchor)
            elif kind in ("rect", "circle"):
                if kind == "rect":
                    x, y = item["x"], item["y"]
                    box = (x, y, x + item["width"], y + item["height"])
                else:
                    x, y, r = item["x"], item["y"], item["radius"]
                    box = (x - r, y - r, x + r, y + r)
                method = draw.rectangle if kind == "rect" else draw.ellipse
                method(tuple(round(v * scale) for v in box), fill=item["fill"],
                       outline=INK, width=round(2.5 * scale))
            else:
                points = [(round(x * scale), round(y * scale)) for x, y in item["points"]]
                if kind == "line":
                    draw.line(points, fill=INK, width=round(2.5 * scale), joint="curve")
                else:
                    draw.polygon(points, fill=INK)
        image.save(path, dpi=(200, 200))


def overall_diagram():
    scene = Scene(1460, 310)
    scene.text(730, 42, "整体系统框图", size=34, bold=True)
    scene.text(160, 155, "X(s)", size=29)
    scene.text(160, 207, "输入 x(t)", size=23)
    scene.wire([(235, 180), (480, 180)])
    scene.rect(480, 112, 500, 136)
    scene.text(560, 180, "H(s) =", size=30)
    scene.text(790, 148, numerator(), size=29)
    scene.wire([(655, 180), (925, 180)], arrow=False)
    scene.text(790, 211, denominator(), size=29)
    scene.wire([(980, 180), (1225, 180)])
    scene.text(1300, 155, "Y(s)", size=29)
    scene.text(1300, 207, "输出 y(t)", size=23)
    scene.text(730, 282, "零初始条件：Y(s) = H(s)X(s)", size=22, color=ACCENT)
    return scene


def direct_form_ii():
    scene = Scene(1460, 700)
    scene.text(730, 42, "直接二型结构框图（连续时间）", size=34, bold=True)
    scene.text(730, 89, "两个积分器共用状态链；Σ 将各输入相加，反馈支路已包含负增益。",
               size=23, color=ACCENT)

    # 主链：输入求和 -> 积分器 -> w1 -> 积分器 -> w2。
    scene.text(95, 246, "x(t)", size=29)
    scene.wire([(85, 280), (232, 280)])
    scene.summer(260, 280)
    scene.wire([(288, 280), (480, 280)])
    scene.text(397, 247, "q(t)", size=26)
    scene.block(480, 242, 120, 76, "1/s")
    scene.wire([(600, 280), (750, 280)])
    scene.block(750, 242, 120, 76, "1/s")
    scene.wire([(870, 280), (1020, 280)])
    scene.text(695, 344, "w1(t)", size=26, anchor="start")
    scene.text(953, 344, "w2(t)", size=26, anchor="start")

    # 分子支路：w1 * B1 与 w2 * B2 在输出求和。
    scene.wire([(680, 280), (680, 160), (900, 160)])
    scene.block(900, 130, 120, 60, str(B1))
    scene.wire([(1020, 160), (1190, 160), (1190, 252)])
    scene.block(1020, 250, 120, 60, str(B2))
    scene.wire([(1140, 280), (1162, 280)])
    scene.summer(1190, 280)
    scene.wire([(1218, 280), (1370, 280)])
    scene.text(1340, 246, "y(t)", size=29)

    # 分母反馈：两条支路分别进入输入求和器，没有把两根线直接并接。
    scene.wire([(680, 280), (680, 410), (570, 410)])
    scene.block(450, 380, 120, 60, str(-A1).replace("-", "−"))
    scene.wire([(450, 410), (260, 410), (260, 308)])
    scene.wire([(940, 280), (940, 510), (570, 510)])
    scene.block(450, 480, 120, 60, str(-A2).replace("-", "−"))
    scene.wire([(450, 510), (180, 510), (180, 350), (240, 300)])
    scene.node(680, 280)
    scene.node(940, 280)

    q_equation = "q = x" + signed_term(-A1, "w1") + signed_term(-A2, "w2")
    first_output = "w1" if B1 == 1 else f"{B1}w1"
    y_equation = "y = " + first_output + signed_term(B2, "w2")
    scene.text(730, 592, q_equation + "；  w1 = ∫ q dt；  w2 = ∫ w1 dt", size=25)
    scene.text(730, 635, y_equation + "；  初始状态 w1(0) = w2(0) = 0", size=25)
    scene.text(730, 677, "1/s 表示积分器；实心点表示分支；无输入到输出的直通支路。",
               size=22, color=ACCENT)
    return scene


def main():
    overall = overall_diagram()
    direct = direct_form_ii()
    combined = Scene(1460, 1040)
    combined.extend(overall, 0)
    combined.wire([(55, 325), (1405, 325)], arrow=False)
    combined.extend(direct, 340)
    drawings = {"系统整体框图": overall, "直接二型结构框图": direct, "系统框图总览": combined}
    try:
        import PIL  # noqa: F401
        png_available = True
    except ImportError:
        png_available = False
    for name, scene in drawings.items():
        scene.save_svg(OUTPUT_DIR / f"{name}.svg")
        if png_available:
            scene.save_png(OUTPUT_DIR / f"{name}.png")
        print(f"已生成：{name}.svg" + (f"、{name}.png" if png_available else ""))
    if not png_available:
        print("SVG 已完整生成。若还需要 PNG，可安装 Pillow：python -m pip install pillow")


if __name__ == "__main__":
    main()
