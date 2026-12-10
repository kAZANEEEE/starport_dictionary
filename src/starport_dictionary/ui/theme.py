r"""Starport 观测台星图主题：低亮度星点、坐标航线与黄铜航标。"""

from __future__ import annotations

import random
import re
from pathlib import Path

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QWidget

# ---------------- 颜色：蓝黑底、雾灰文字、单一黄铜航标 ----------------
BG = "#090E14"
SURFACE = "#111820"
SURFACE_2 = "#19232D"
LINE = "#29343D"
LINE_STRONG = "#424E58"
TEXT = "#E5E3DC"
TEXT_2 = "#A5ADB0"
TEXT_3 = "#7D8B92"
TEXT_4 = "#59666E"
ACCENT = "#B9A16A"
ACCENT_DIM = "#756543"
OK = "#8DAA90"
BAD = "#BA786F"
CODE_BG = "#0C131A"

DEFAULT_ACCENT = "#B9A16A"
ACCENT_PRESETS = {
    "黄铜": "#B9A16A",
    "海雾蓝": "#7896A5",
    "矿石绿": "#82977F",
    "港湾陶土": "#B47D70",
}
_ACTIVE_MODE = "dark"
_ACTIVE_ACCENT = DEFAULT_ACCENT

_DARK_COLORS = {
    "BG": BG, "SURFACE": SURFACE, "SURFACE_2": "#151D25",
    "LINE": LINE, "LINE_STRONG": LINE_STRONG,
    "TEXT": TEXT, "TEXT_2": TEXT_2, "TEXT_3": TEXT_3, "TEXT_4": TEXT_4,
    "CODE_BG": CODE_BG, "OK": OK, "BAD": BAD,
}
_LIGHT_COLORS = {
    "BG": "#F0F2EF", "SURFACE": "#F8F9F6", "SURFACE_2": "#E8ECE8",
    "LINE": "#D1D8D3", "LINE_STRONG": "#AAB5AE",
    "TEXT": "#202926", "TEXT_2": "#4D5A55", "TEXT_3": "#65736D", "TEXT_4": "#78847F",
    "CODE_BG": "#E9EDE9", "OK": "#557452", "BAD": "#A34F43",
}


def active_theme() -> tuple[str, str]:
    return _ACTIVE_MODE, _ACTIVE_ACCENT


def set_active_theme(mode: str, accent: str) -> None:
    global _ACTIVE_MODE, _ACTIVE_ACCENT
    _ACTIVE_MODE = mode if mode in {"dark", "light"} else "dark"
    _ACTIVE_ACCENT = accent if re.fullmatch(r"#[0-9A-Fa-f]{6}", accent or "") else DEFAULT_ACCENT


def theme_color(name: str) -> str:
    colors = _DARK_COLORS if _ACTIVE_MODE == "dark" else _LIGHT_COLORS
    if name == "ACCENT":
        return _active_accent()
    if name == "ACCENT_DIM":
        return _active_accent().darker(125).name() if _ACTIVE_MODE == "light" else _active_accent().darker(145).name()
    return colors.get(name, _DARK_COLORS.get(name, TEXT))


def _active_accent() -> QColor:
    color = QColor(_ACTIVE_ACCENT)
    return color.darker(140) if _ACTIVE_MODE == "light" else color


def render_stylesheet(mode: str = "dark", accent: str = DEFAULT_ACCENT) -> str:
    """把单份组件样式映射到夜间/白昼主题和当前强调色。"""
    source = load_stylesheet()
    if not source:
        return ""
    set_active_theme(mode, accent)
    colors = _DARK_COLORS if _ACTIVE_MODE == "dark" else _LIGHT_COLORS
    selected_accent = _active_accent()
    accent_dim = selected_accent.darker(145 if _ACTIVE_MODE == "dark" else 125).name()
    accent_hover = selected_accent.lighter(112).name() if _ACTIVE_MODE == "dark" else selected_accent.darker(108).name()
    accent_text = "#E9DDBD" if _ACTIVE_MODE == "dark" else selected_accent.name()
    token_map = {
        "#090E14": colors["BG"], "#111820": colors["SURFACE"],
        "#19232D": colors["SURFACE_2"], "#151D25": colors["SURFACE_2"],
        "#29343D": colors["LINE"], "#424E58": colors["LINE_STRONG"],
        "#E5E3DC": colors["TEXT"], "#A5ADB0": colors["TEXT_2"],
        "#7D8B92": colors["TEXT_3"], "#59666E": colors["TEXT_4"],
        "#C6C8C4": colors["TEXT_2"], "#62563D": accent_dim,
        "#0C131A": colors["CODE_BG"], "#0D141B": colors["CODE_BG"],
        "#B9A16A": selected_accent.name(), "#756543": accent_dim,
        "#C7AE74": accent_hover, "#C8B17D": accent_hover,
        "#E9DDBD": accent_text, "#8F7A50": accent_dim,
        "#8DAA90": colors["OK"], "#9DB49F": colors["OK"],
        "#BA786F": colors["BAD"], "#C89C88": colors["BAD"],
        "#201E19": colors["SURFACE_2"], "#465B4B": colors["LINE_STRONG"],
        "#171F1A": colors["SURFACE"], "#61483F": colors["LINE_STRONG"],
        "#211B19": colors["SURFACE_2"], "#202A33": colors["SURFACE_2"],
        "#131C25": colors["SURFACE_2"], "#D2B27A": accent_hover,
        "#8F7A50": accent_dim,
    }
    return re.sub(
        "|".join(re.escape(key) for key in sorted(token_map, key=len, reverse=True)),
        lambda match: token_map[match.group(0)],
        source,
    )

# ---------------- 字号（7 档） ----------------
FS_MICRO = 11    # 等宽大写标签
FS_SMALL = 12    # 辅助说明
FS_BODY = 13     # 正文
FS_LEAD = 15     # 引导段
FS_TITLE = 19    # 条目标题
FS_H2 = 24       # 详情页标题
FS_HERO = 32     # 首页主张

RADIUS = 2       # 唯一一档圆角

APP_NAME = "Starport Dictionary"
APP_VERSION = "0.1.1"


def assets_dir() -> Path:
    import sys

    if getattr(sys, "frozen", False):
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
        bundled = base / "assets"
        if bundled.is_dir():
            return bundled
        return Path(sys.executable).parent / "assets"
    return Path(__file__).resolve().parents[3] / "assets"


def icon_path() -> Path:
    return assets_dir() / "icon.png"


def qss_path() -> Path:
    return Path(__file__).resolve().parent / "resources" / "dark.qss"


def load_stylesheet() -> str:
    p = qss_path()
    if not p.is_file():
        return ""
    return p.read_text(encoding="utf-8")


class StarfieldBackground(QWidget):
    """安静的导航星图：微弱星点、坐标弧线与一处泊位标记。"""

    def __init__(self, parent: QWidget | None = None, count: int = 46) -> None:
        super().__init__(parent)
        rnd = random.Random(20261122)
        self._dots = [(rnd.random(), rnd.random(), rnd.random()) for _ in range(count)]
        self.setAttribute(Qt.WA_TransparentForMouseEvents, True)

    def paintEvent(self, event) -> None:  # noqa: N802
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, False)
        w, h = self.width(), self.height()

        painter.fillRect(self.rect(), QColor(theme_color("BG")))
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setPen(Qt.NoPen)
        for rx, ry, a in self._dots:
            alpha = int(18 + a * 52)
            dot = QColor(theme_color("TEXT_2"))
            dot.setAlpha(alpha)
            painter.setBrush(dot)
            radius = 0.6 + a * 0.7
            painter.drawEllipse(QPointF(rx * w, ry * h), radius, radius)

        # 只在边缘留下低对比的坐标弧，内容区保持安静。
        cx, cy = w * 0.91, h * 0.16
        grid = QColor(theme_color("TEXT_3"))
        grid.setAlpha(28)
        painter.setPen(QPen(grid, 1))
        painter.drawArc(int(cx - 92), int(cy - 92), 184, 184, 205 * 16, 118 * 16)
        painter.drawArc(int(cx - 64), int(cy - 64), 128, 128, 210 * 16, 105 * 16)
        accent = QColor(theme_color("ACCENT"))
        accent.setAlpha(90)
        painter.setPen(QPen(accent, 1))
        painter.drawLine(int(cx - 4), int(cy), int(cx + 4), int(cy))
        painter.drawLine(int(cx), int(cy - 4), int(cx), int(cy + 4))
        painter.setPen(QPen(grid, 1, Qt.DashLine))
        painter.drawLine(int(w * 0.70), int(cy), int(cx - 10), int(cy))
        painter.end()
