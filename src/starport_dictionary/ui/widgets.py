r"""可复用控件（冷纸工程手册版）。

2026-11-22 重做要点：
- 徽章不再是彩色圆角块，改成等宽小字（层级用颜色，不用形状）
- 候选行不是卡片，是"一行字 + 一条细线"
- 代码块去掉圆角与外框，只留上下两条线
"""

from __future__ import annotations

import re

from PySide6.QtCore import QEasingCurve, QPropertyAnimation, Qt, Signal, Property
from PySide6.QtGui import QColor, QFont, QPainter, QSyntaxHighlighter, QTextCharFormat
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QStyle,
    QStyleOptionButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from starport_dictionary.ui.theme import (
    CODE_BG,
    FS_MICRO,
    OK,
    theme_color,
)


class MotionButton(QPushButton):
    """短促的一像素按压/抬起反馈；只移动绘制内容，不扰动布局。"""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._offset = 0.0
        self._motion = QPropertyAnimation(self, b"verticalOffset", self)
        self._motion.setDuration(92)
        self._motion.setEasingCurve(QEasingCurve.Type.OutBack)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

    def get_vertical_offset(self) -> float:
        return self._offset

    def set_vertical_offset(self, value: float) -> None:
        self._offset = value
        self.update()

    verticalOffset = Property(float, get_vertical_offset, set_vertical_offset)

    def _move_to(self, value: float) -> None:
        self._motion.stop()
        self._motion.setStartValue(self._offset)
        self._motion.setEndValue(value)
        self._motion.start()

    def enterEvent(self, event) -> None:  # noqa: N802
        self._move_to(-0.7)
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:  # noqa: N802
        self._move_to(0.0)
        super().leaveEvent(event)

    def mousePressEvent(self, event) -> None:  # noqa: N802
        super().mousePressEvent(event)
        self._move_to(0.8)

    def mouseReleaseEvent(self, event) -> None:  # noqa: N802
        super().mouseReleaseEvent(event)
        self._move_to(-0.7 if self.rect().contains(event.position().toPoint()) else 0.0)

    def paintEvent(self, event) -> None:  # noqa: N802
        painter = QPainter(self)
        painter.translate(0, self._offset)
        option = QStyleOptionButton()
        self.initStyleOption(option)
        self.style().drawControl(QStyle.ControlElement.CE_PushButton, option, painter, self)
        painter.end()


def mono_label(text: str, parent: QWidget | None = None) -> QLabel:
    """等宽小标签。

    2026-11-22 修正：给拉丁字母加字距好看，但中文会被撑成"其 他 相 关"。
    所以只用等宽字体、不加字距（字距交给 QSS 的 0.5px 统一处理）。
    """
    lab = QLabel(text, parent)
    lab.setObjectName("Label")
    return lab


class Wordmark(QWidget):
    """观测台航标：用十字坐标、恒星点与断环表示停靠位置。"""

    def __init__(self, size: int = 16, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._size = size
        self.setFixedSize(size, size)

    def paintEvent(self, event) -> None:  # noqa: N802
        from PySide6.QtCore import QPointF
        from PySide6.QtGui import QColor, QPainter, QPen

        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.setPen(QPen(QColor(theme_color("ACCENT")), 1.0))
        c = self._size / 2.0
        orbit_r = self._size * 0.37
        p.drawArc(int(c-orbit_r), int(c-orbit_r), int(orbit_r*2), int(orbit_r*2), 24*16, 300*16)
        long_r = self._size / 2.0 - 1.0
        short_r = long_r * 0.14
        pts = []
        for i in range(8):                      # 四角星：长短交替的 8 个顶点
            ang = i * 3.14159265 / 4.0
            r = long_r if i % 2 == 0 else short_r
            import math

            pts.append(QPointF(c + r * math.cos(ang), c + r * math.sin(ang)))
        for i in range(len(pts)):
            p.drawLine(pts[i], pts[(i + 1) % len(pts)])
        p.setBrush(QColor(229, 218, 185, 235))
        p.setPen(Qt.NoPen)
        p.drawEllipse(QPointF(c, c), max(0.8, self._size * 0.055), max(0.8, self._size * 0.055))
        p.end()


class Badge(QLabel):
    """层级标记：等宽小字，颜色区分，不加底色/圆角。"""

    LEVELS = {
        "builtin": "BUILTIN",
        "stdlib": "STDLIB",
        "thirdparty": "3RD-PARTY",
        "unknown": "UNSET",
    }

    def __init__(self, text: str, level: str = "unknown", parent: QWidget | None = None) -> None:
        super().__init__(text, parent)
        self.setObjectName("Badge")
        self.setProperty("level", level)
        self.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)


# ---------------- Markdown → 富文本 ----------------
_CODE_RE = re.compile(r"`([^`]+)`")
_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")


def first_sentence(text: str, limit: int = 70) -> str:
    t = (text or "").strip().replace("\n", " ")
    t = t.replace("**", "").replace("`", "")
    if not t:
        return ""
    cut = t.split("。")[0]
    return cut if len(cut) <= limit else cut[: limit - 1] + "…"


def md_to_html(text: str) -> str:
    if not text:
        return ""
    out = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    out = _BOLD_RE.sub(r"<b>\1</b>", out)
    out = _CODE_RE.sub('<span style="font-family:Consolas,monospace;">\\1</span>', out)
    lines = []
    for raw in out.split("\n"):
        line = raw.rstrip()
        if line.startswith("- "):
            lines.append('<div style="margin-left:8px;">·&nbsp;' + line[2:] + "</div>")
        elif re.match(r"^\d+\.", line):
            lines.append(
                '<div style="margin:0 0 5px 2px;">' + line + "</div>"
            )
        elif line:
            lines.append('<div style="margin:0 0 6px 0;">' + line + "</div>")
        else:
            lines.append("")
    return "".join(lines)


# ---------------- Python 高亮 ----------------
class PythonHighlighter(QSyntaxHighlighter):
    """低饱和高亮：关键字黄铜、字符串橄榄、注释灰、数字暖黄。"""

    def __init__(self, document) -> None:
        super().__init__(document)
        rules: list[tuple[re.Pattern, QTextCharFormat]] = []

        kw = QTextCharFormat()
        kw.setForeground(QColor(theme_color("ACCENT")))
        kw.setFontWeight(QFont.DemiBold)
        rules.append((
            re.compile(
                r"\b(def|class|return|if|elif|else|for|while|try|except|finally|with|as|"
                r"import|from|in|not|and|or|is|None|True|False|lambda|yield|pass|break|"
                r"continue|raise|global|assert|del|await|async)\b"
            ),
            kw,
        ))

        string_fmt = QTextCharFormat()
        string_fmt.setForeground(QColor(OK))
        rules.append((re.compile(r'"[^"\n]*"|\'[^\'\n]*\''), string_fmt))

        comment_fmt = QTextCharFormat()
        comment_fmt.setForeground(QColor(theme_color("TEXT_3")))
        comment_fmt.setFontItalic(True)
        rules.append((re.compile(r"#[^\n]*"), comment_fmt))

        num_fmt = QTextCharFormat()
        num_fmt.setForeground(QColor(theme_color("ACCENT")))
        rules.append((re.compile(r"\b\d+(\.\d+)?\b"), num_fmt))

        fn_fmt = QTextCharFormat()
        fn_fmt.setForeground(QColor(theme_color("TEXT")))
        rules.append((re.compile(r"\b(print|len|str|int|float|list|dict|set|tuple|open|"
                                 r"range|enumerate|zip|sorted|sum|min|max|any|all)\b"), fn_fmt))
        self._rules = rules

    def highlightBlock(self, text: str) -> None:  # noqa: N802
        self._rules[0][1].setForeground(QColor(theme_color("ACCENT")))
        self._rules[2][1].setForeground(QColor(theme_color("TEXT_3")))
        self._rules[3][1].setForeground(QColor(theme_color("ACCENT")))
        self._rules[4][1].setForeground(QColor(theme_color("TEXT")))
        for pattern, fmt in self._rules:
            for m in pattern.finditer(text):
                self.setFormat(m.start(), m.end() - m.start(), fmt)


# ---------------- 代码块 ----------------
class CodeBlock(QFrame):
    def __init__(self, code: str, language: str = "python", parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("CodeFrame")
        self._code = code.rstrip("\n")

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        header = QWidget(self)
        hb = QHBoxLayout(header)
        hb.setContentsMargins(12, 8, 6, 6)
        hb.setSpacing(8)
        hb.addWidget(mono_label(language.upper(), header))
        hb.addStretch(1)
        self.copy_btn = MotionButton("COPY", header)
        self.copy_btn.setObjectName("CopyBtn")
        self.copy_btn.setCursor(Qt.PointingHandCursor)
        self.copy_btn.clicked.connect(self._copy)
        hb.addWidget(self.copy_btn)
        root.addWidget(header)

        self.editor = QPlainTextEdit(self)
        self.editor.setObjectName("CodeEdit")
        self.editor.setPlainText(self._code)
        self.editor.setReadOnly(True)
        self.editor.setLineWrapMode(QPlainTextEdit.NoWrap)
        lines = max(1, self._code.count("\n") + 1)
        line_h = self.editor.fontMetrics().lineSpacing()
        self.editor.setFixedHeight(min(lines + 1, 24) * line_h + 14)
        root.addWidget(self.editor)

        self._highlighter = PythonHighlighter(self.editor.document())

    def _copy(self) -> None:
        QApplication.clipboard().setText(self._code)
        self.copy_btn.setText("COPIED")
        from PySide6.QtCore import QTimer

        QTimer.singleShot(1200, lambda: self.copy_btn.setText("COPY"))


# ---------------- 区块 ----------------
class Section(QWidget):
    """标题（等宽小字）+ 正文。区块之间靠间距和一条线分开，不套盒子。"""

    def __init__(self, title: str, body: str, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(8)

        lay.addWidget(mono_label(title, self))

        b = QLabel(md_to_html(body), self)
        b.setObjectName("Body")
        b.setWordWrap(True)
        b.setTextFormat(Qt.RichText)
        b.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        lay.addWidget(b)


class Rule(QFrame):
    """一条 1px 横线，用来分组。"""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("Ruler")
        self.setFixedHeight(1)


# ---------------- 可点区块 ----------------
class ClickableFrame(QFrame):
    clicked = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setCursor(Qt.PointingHandCursor)

    def set_selected(self, on: bool) -> None:
        if self.property("selected") != on:
            self.setProperty("selected", on)
            self.style().unpolish(self)
            self.style().polish(self)

    def mousePressEvent(self, event) -> None:  # noqa: N802
        if event.button() == Qt.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)


# ---------------- 候选行 ----------------
class CandidateRow(ClickableFrame):
    """一行：序号（等宽）+ 标题 + 层级 + ID + 一句话效果。"""

    chosen = Signal(str)

    def __init__(self, entry_id: str, title: str, description: str, origin: str,
                 index: int = 0, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("Candidate")
        self.setFocusPolicy(Qt.NoFocus)
        self.entry_id = entry_id

        lay = QVBoxLayout(self)
        lay.setContentsMargins(12, 9, 12, 9)
        lay.setSpacing(3)

        top = QHBoxLayout()
        top.setSpacing(10)
        idx = QLabel(f"{index:02d}", self)
        idx.setObjectName("MonoId")
        idx.setFixedWidth(20)
        top.addWidget(idx)

        name = QLabel(title, self)
        name.setObjectName("RowTitle")
        top.addWidget(name)

        top.addWidget(Badge(
            Badge.LEVELS.get(origin, "UNSET"), origin or "unknown", self,
        ))
        top.addStretch(1)

        ident = QLabel(entry_id, self)
        ident.setObjectName("MonoId")
        top.addWidget(ident)
        lay.addLayout(top)

        desc = first_sentence(description, 80)
        if desc:
            d = QLabel(desc, self)
            d.setObjectName("Muted")
            d.setWordWrap(True)
            d.setContentsMargins(30, 0, 0, 0)
            lay.addWidget(d)

        self.clicked.connect(lambda: self.chosen.emit(self.entry_id))
