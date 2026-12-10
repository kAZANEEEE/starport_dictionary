r"""低开销的短行程切屏：进场、越位一点、落位；不抓屏、不做淡化。"""

from __future__ import annotations

from PySide6.QtCore import QEasingCurve, QPoint, QPropertyAnimation
from PySide6.QtWidgets import QStackedWidget, QWidget


class ScreenTransitions:
    """让新页面沿阅读方向短移入，再以一次小越位停靠。"""

    DURATION_MS = 148
    TRAVEL_PX = 24

    def __init__(self, stack: QStackedWidget) -> None:
        self._stack = stack
        self._animation: QPropertyAnimation | None = None
        self._animated_page: QWidget | None = None
        self._base_pos = QPoint()

    def goto(self, index: int, *, forward: bool = True) -> None:
        if index == self._stack.currentIndex():
            return
        self._stop_animation()
        self._stack.setCurrentIndex(index)
        page = self._stack.currentWidget()
        if page is None:
            return

        base = page.pos()
        self._base_pos = base
        direction = 1 if forward else -1
        start = base + QPoint(direction * self.TRAVEL_PX, 0)
        settle = base + QPoint(-direction * 2, 0)
        page.move(start)

        animation = QPropertyAnimation(page, b"pos", self._stack)
        animation.setDuration(self.DURATION_MS)
        animation.setEasingCurve(QEasingCurve.Type.Linear)
        animation.setStartValue(start)
        animation.setKeyValueAt(0.70, settle)
        animation.setEndValue(base)
        animation.finished.connect(lambda p=page, pos=base: p.move(pos))
        self._animation = animation
        self._animated_page = page
        animation.start()

    def _stop_animation(self) -> None:
        if self._animation is not None:
            self._animation.stop()
        if self._animated_page is not None:
            self._animated_page.move(self._base_pos)
        self._animation = None
        self._animated_page = None

    def cancel_all(self) -> None:
        self._stop_animation()
