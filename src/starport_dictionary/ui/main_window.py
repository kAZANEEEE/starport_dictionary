r"""主窗口：单窗口三屏 + 快捷键 + 后端调用。

这一层是**唯一**同时认识 UI 和 backend 的地方——页面只发信号，后端只被这里调用。
"""

from __future__ import annotations

from PySide6.QtCore import QPoint, QSize, Qt
from PySide6.QtGui import QActionGroup, QColor, QIcon, QKeySequence, QPixmap, QShortcut, QSyntaxHighlighter
from PySide6.QtWidgets import (
    QApplication,
    QColorDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMenu,
    QStackedWidget,
    QVBoxLayout,
    QWidgetAction,
    QWidget,
)

from starport_dictionary.api.backend import SearchBackend
from starport_dictionary.ui.store import FeedbackRecord, FeedbackStore, RecentStore, UiStateStore
from starport_dictionary.ui.theme import (
    ACCENT_PRESETS,
    APP_NAME,
    APP_VERSION,
    DEFAULT_ACCENT,
    StarfieldBackground,
    icon_path,
    render_stylesheet,
)
from starport_dictionary.ui.transitions import ScreenTransitions
from starport_dictionary.ui.views import DetailView, HomeView, ResultsView
from starport_dictionary.ui.widgets import MotionButton, Wordmark, mono_label

PAGE_HOME, PAGE_RESULTS, PAGE_DETAIL = 0, 1, 2


class NavigationRail(QWidget):
    """Persistent Starport route index shared by all three screens."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("NavRail")
        self.setFixedWidth(174)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 4, 0, 4)
        lay.setSpacing(0)

        brand = QHBoxLayout()
        brand.setSpacing(9)
        brand.addWidget(Wordmark(18, self))
        word = QVBoxLayout()
        word.setSpacing(1)
        name = QLabel("STARPORT", self)
        name.setObjectName("RailBrand")
        sub = QLabel("KNOWLEDGE PORT", self)
        sub.setObjectName("RailSub")
        word.addWidget(name)
        word.addWidget(sub)
        brand.addLayout(word)
        lay.addLayout(brand)
        lay.addSpacing(42)
        lay.addWidget(mono_label("NAVIGATION", self))
        lay.addSpacing(12)

        self.steps: list[QWidget] = []
        for index, title in enumerate(("描述需求", "选择条目", "使用代码"), start=1):
            row = QWidget(self)
            row.setObjectName("RouteStep")
            row.setProperty("active", index == 1)
            row_lay = QHBoxLayout(row)
            row_lay.setContentsMargins(7, 10, 4, 10)
            row_lay.setSpacing(10)
            number = QLabel(f"{index:02d}", row)
            number.setObjectName("RouteNumber")
            label = QLabel(title, row)
            label.setObjectName("RouteLabel")
            row_lay.addWidget(number)
            row_lay.addWidget(label)
            row_lay.addStretch(1)
            lay.addWidget(row)
            self.steps.append(row)
            if index < 3:
                line = QFrame(self)
                line.setObjectName("RouteConnector")
                line.setFixedSize(1, 18)
                line.setContentsMargins(16, 0, 0, 0)
                lay.addWidget(line, alignment=Qt.AlignLeft)

        lay.addSpacing(20)
        self.caption = QLabel("描述 → 匹配 → 使用", self)
        self.caption.setObjectName("RailCaption")
        self.caption.setWordWrap(True)
        lay.addWidget(self.caption)
        lay.addStretch(1)

        lay.addWidget(mono_label("LOCAL KNOWLEDGE", self))
        offline = QLabel("离线可查 · 177 条", self)
        offline.setObjectName("RailOffline")
        lay.addWidget(offline)

        lay.addSpacing(12)
        self.appearance = MotionButton("◐  外观", self)
        self.appearance.setObjectName("Ghost")
        self.appearance.setCursor(Qt.PointingHandCursor)
        self.appearance.setToolTip("明暗模式与强调色")
        lay.addWidget(self.appearance)

    def set_step(self, current: int) -> None:
        for i, row in enumerate(self.steps):
            row.setProperty("active", i == current)
            row.style().unpolish(row)
            row.style().polish(row)


class MainWindow(QMainWindow):
    def __init__(self, backend: SearchBackend, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.backend = backend
        self.feedback = FeedbackStore()
        self.recent = RecentStore()
        self.ui_state = UiStateStore()
        self._theme_mode = "light" if self.ui_state.get("theme_mode", "dark") == "light" else "dark"
        saved_accent = QColor(self.ui_state.get("theme_accent", DEFAULT_ACCENT))
        self._theme_accent = saved_accent.name() if saved_accent.isValid() else DEFAULT_ACCENT
        self._last_query = ""

        self.setWindowTitle(f"{APP_NAME} {APP_VERSION}")
        icon = icon_path()
        if icon.is_file():
            self.setWindowIcon(QIcon(str(icon)))
        self.resize(1080, 760)
        self.setMinimumSize(880, 620)

        # 星图背景 + 常驻导航脊柱 + 页面内容
        self._bg = StarfieldBackground(self)
        central = QWidget(self)
        central.setObjectName("Root")

        outer = QHBoxLayout(central)
        outer.setContentsMargins(28, 22, 28, 16)
        outer.setSpacing(22)

        self.rail = NavigationRail(central)
        outer.addWidget(self.rail)
        divider = QFrame(central)
        divider.setObjectName("RailDivider")
        divider.setFixedWidth(1)
        outer.addWidget(divider)

        self.stack = QStackedWidget(central)
        self.home = HomeView(self.stack)
        self.results = ResultsView(self.stack)
        self.detail = DetailView(self.stack)
        self.stack.addWidget(self.home)
        self.stack.addWidget(self.results)
        self.stack.addWidget(self.detail)

        # 主内容区
        holder = QWidget(central)
        hl = QVBoxLayout(holder)
        hl.setContentsMargins(0, 4, 0, 4)
        hl.addWidget(self.stack)
        outer.addWidget(holder, 1)
        self.setCentralWidget(central)

        # 状态栏
        self.status = QLabel("", self)
        self.status.setObjectName("Status")
        self.statusBar().addPermanentWidget(self.status)

        # 接线
        self.home.submitted.connect(self.do_search)
        self.home.language_changed.connect(self.on_language_changed)
        self.results.back_requested.connect(self.go_home)
        self.results.search_again.connect(self.do_search)
        self.results.entry_chosen.connect(self.open_entry)
        self.results.feedback_given.connect(self.on_feedback)
        self.detail.back_requested.connect(self.go_results)
        self.detail.entry_chosen.connect(self.open_entry)

        # 快捷键
        QShortcut(QKeySequence("Ctrl+K"), self, self.focus_search)
        QShortcut(QKeySequence("Escape"), self, self.on_escape)
        QShortcut(QKeySequence("Ctrl+Q"), self, self.close)

        self.transitions = ScreenTransitions(self.stack)
        self.stack.currentChanged.connect(self.rail.set_step)
        self.rail.appearance.clicked.connect(self._show_appearance_menu)
        self._apply_theme()

        self.home.set_recent(self.recent.load())
        self._load_languages()
        self._update_status()
        self.home.focus_input()

    def _build_appearance_menu(self) -> QMenu:
        menu = QMenu(self)
        mode_group = QActionGroup(menu)
        mode_group.setExclusive(True)
        for label, mode in (("暗夜模式", "dark"), ("白昼模式", "light")):
            action = menu.addAction(label)
            action.setCheckable(True)
            action.setChecked(self._theme_mode == mode)
            action.triggered.connect(lambda _checked=False, value=mode: self._set_theme_mode(value))
            mode_group.addAction(action)

        menu.addSeparator()
        caption = menu.addAction("强调色")
        caption.setEnabled(False)
        row = QWidget(self)
        row_lay = QHBoxLayout(row)
        row_lay.setContentsMargins(10, 5, 10, 5)
        row_lay.setSpacing(5)
        self._swatch_buttons: list[tuple[MotionButton, str]] = []
        for name, color in ACCENT_PRESETS.items():
            button = MotionButton("", row)
            button.setObjectName("ColorSwatch")
            button.setFixedSize(24, 19)
            button.setToolTip(name)
            button.setAccessibleName(name)
            swatch = QPixmap(15, 10)
            swatch.fill(QColor(color))
            button.setIcon(QIcon(swatch))
            button.setIconSize(QSize(15, 10))
            button.clicked.connect(lambda _checked=False, value=color: self._set_theme_accent(value))
            row_lay.addWidget(button)
            self._swatch_buttons.append((button, color))
        self._custom_swatch = MotionButton("+", row)
        self._custom_swatch.setObjectName("CustomSwatch")
        self._custom_swatch.setFixedSize(24, 19)
        self._custom_swatch.setToolTip("当前色 · 点击自选")
        self._custom_swatch.clicked.connect(self._choose_theme_accent)
        row_lay.addWidget(self._custom_swatch)
        swatches = QWidgetAction(menu)
        swatches.setDefaultWidget(row)
        menu.addAction(swatches)
        self._appearance_menu = menu
        self._refresh_swatch_selection()
        return menu

    def _show_appearance_menu(self) -> None:
        menu = getattr(self, "_appearance_menu", None) or self._build_appearance_menu()
        origin = self.rail.appearance.mapToGlobal(QPoint(0, 0))
        menu.popup(QPoint(origin.x(), origin.y() - menu.sizeHint().height()))

    def _apply_theme(self) -> None:
        app = QApplication.instance()
        if app is None:
            return
        app.setStyleSheet(render_stylesheet(self._theme_mode, self._theme_accent))
        for widget in self.findChildren(QWidget):
            widget.update()
        for highlighter in self.findChildren(QSyntaxHighlighter):
            highlighter.rehighlight()
        self._refresh_swatch_selection()

    def _set_theme_mode(self, mode: str) -> None:
        self._theme_mode = mode
        self.ui_state.set("theme_mode", mode)
        self._apply_theme()

    def _set_theme_accent(self, accent: str) -> None:
        self._theme_accent = accent
        self.ui_state.set("theme_accent", accent)
        self._apply_theme()
        self._appearance_menu.hide()

    def _choose_theme_accent(self) -> None:
        color = QColorDialog.getColor(QColor(self._theme_accent), self, "选择强调色")
        if color.isValid():
            self._set_theme_accent(color.name())

    def _refresh_swatch_selection(self) -> None:
        custom_button = getattr(self, "_custom_swatch", None)
        if custom_button is not None:
            custom = QPixmap(15, 10)
            custom.fill(QColor(self._theme_accent))
            custom_button.setIcon(QIcon(custom))
            custom_button.setIconSize(QSize(12, 8))
            custom_button.setToolTip(f"当前色 {self._theme_accent} · 点击自选")
        for button, color in getattr(self, "_swatch_buttons", []):
            button.setProperty("selected", color.lower() == self._theme_accent.lower())
            button.style().unpolish(button)
            button.style().polish(button)
        if custom_button is not None:
            custom_button.setProperty(
                "selected", self._theme_accent.lower() not in {color.lower() for color in ACCENT_PRESETS.values()}
            )
            custom_button.style().unpolish(custom_button)
            custom_button.style().polish(custom_button)

    # ---------- 布局事件：背景铺满 ----------
    def resizeEvent(self, event) -> None:  # noqa: N802
        self._bg.setGeometry(self.rect())
        super().resizeEvent(event)

    # ---------- 状态栏 ----------
    def _update_status(self) -> None:
        try:
            stats = self.backend.stats()
            self.status.setText(
                f"{stats.entry_count} ENTRIES   {stats.module_count} MODULES   "
                f"{self.feedback.count()} FEEDBACK   v{APP_VERSION}"
            )
            self.home.set_stats(f"{stats.entry_count} 条 / {stats.module_count} 模块")
        except Exception:
            self.status.setText(f"{APP_NAME} {APP_VERSION}")

    # ---------- 导航 ----------
    def focus_search(self) -> None:
        if self.stack.currentIndex() == PAGE_HOME:
            self.home.focus_input()
        else:
            self.results.input.setFocus()
            self.results.input.selectAll()

    # ---------- 语言筛选 ----------
    def _load_languages(self) -> None:
        """下拉框内容来自后端 stats；默认选中上次用的语言。"""
        try:
            stats = self.backend.stats()
        except Exception:
            return
        saved = self.ui_state.get("language", "")
        langs = list(stats.languages)
        self.home.set_languages(langs, saved if any(l == saved for l, _ in langs) else "")

    def on_language_changed(self, language: str) -> None:
        self.ui_state.set("language", language)
        self._update_status()
        # 已经在看结果，就按新语言重搜一遍，别让界面停在旧结果上
        if self.stack.currentIndex() in (PAGE_RESULTS, PAGE_DETAIL) and self._last_query:
            self.do_search(self._last_query)

    def go_home(self) -> None:
        self.transitions.goto(PAGE_HOME, forward=False)

        self.home.set_recent(self.recent.load())
        self._load_languages()
        self.home.focus_input()

    def go_results(self) -> None:
        self.transitions.goto(PAGE_RESULTS, forward=False)

    def on_escape(self) -> None:
        idx = self.stack.currentIndex()
        if idx == PAGE_DETAIL:
            self.go_results()
        elif idx == PAGE_RESULTS:
            self.go_home()

    # ---------- 业务 ----------
    def do_search(self, query: str) -> None:
        q = (query or "").strip()
        if not q:
            return
        self._last_query = q
        resp = self.backend.search(q, limit=8, language=self.home.current_language())
        self.results.show_response(resp)
        self.transitions.goto(PAGE_RESULTS, forward=True)
        self.recent.add(q)
        self._update_status()

    def open_entry(self, entry_id: str) -> None:
        entry = self.backend.get_entry(entry_id)
        if entry is None:
            self.status.setText(f"条目 {entry_id} 未找到")
            return
        self.detail.show_entry(entry)
        self.transitions.goto(PAGE_DETAIL, forward=True)

    def on_feedback(self, verdict: str) -> None:
        resp = getattr(self.results, "_response", None)
        if resp is None or not resp.has_results:
            return
        best = resp.best
        record = FeedbackRecord(
            query=self._last_query,
            verdict=verdict,
            best_entry_id=best.entry_id,
            best_title=best.title,
            candidates=[h.entry_id for h in resp.hits],
            backend=resp.backend,
            app_version=APP_VERSION,
        )
        ok = self.feedback.add(record)
        self.status.setText("已记录反馈，谢谢" if ok else "反馈写入失败（不影响使用）")
        self._update_status()
