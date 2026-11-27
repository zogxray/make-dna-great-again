"""Launch textual-wgpu ModeApp with CRT (cool-retro-term MY) look + F1–F10 modes."""

from __future__ import annotations

import sys

from ..workspaces.base import MODE_LABELS


def _crt_theme():
    """Use the same YDNA_DARK theme as the Textual version — the library
    renders whatever colors the app sends, so there's no reason to use a
    different palette for wgpu."""
    from textual_wgpu.theme import Theme

    from ..theme.harmony import YDNA_DARK

    return Theme(
        name=YDNA_DARK.name,
        primary=YDNA_DARK.primary,
        secondary=YDNA_DARK.secondary,
        warning=YDNA_DARK.warning,
        error=YDNA_DARK.error,
        success=YDNA_DARK.success,
        accent=YDNA_DARK.accent,
        foreground=YDNA_DARK.foreground,
        background=YDNA_DARK.background,
        surface=YDNA_DARK.surface,
        panel=YDNA_DARK.panel,
        boost=YDNA_DARK.boost,
        dark=True,
        variables=dict(YDNA_DARK.variables),
    )


def build_wgpu_app():
    from textual_wgpu import fonts as tw_fonts
    from textual_wgpu.mode_app import ModeApp

    from ..theme import crt
    from .app_api import active_jobs_count, register_click_meta

    register_click_meta()
    tw_fonts.configure(mono_paths=crt.MONO_PATHS, width_scale=crt.WIDTH_SCALE)

    from .wgpu_chat import ChatScreen
    from .wgpu_data import DataScreen
    from .wgpu_genome import GenomeScreen
    from .wgpu_gwas import GwasScreen
    from .wgpu_help import HelpScreen
    from .wgpu_jobs import JobsScreen
    from .wgpu_pgs import PgsScreen
    from .wgpu_reference import ReferenceScreen
    from .wgpu_samples import SamplesScreen
    from .wgpu_tree import TreeScreen

    theme = _crt_theme()
    factories = {
        "genome": GenomeScreen,
        "data": DataScreen,
        "tree": TreeScreen,
        "pgs": PgsScreen,
        "gwas": GwasScreen,
        "reference": ReferenceScreen,
        "chat": ChatScreen,
        "jobs": JobsScreen,
        "samples": SamplesScreen,
        "help": HelpScreen,
    }
    modes = [
        (key, title, factories[key])
        for key, title in MODE_LABELS
    ]

    app = ModeApp(
        modes,
        theme=theme,
        title="MDGA · CRT",
        start="genome",
        post_fx={"bloom": 0.0, "scanlines": 0.0},
    )
    last_jobs = [-1]

    def _poll_jobs() -> None:
        cur = active_jobs_count()
        if cur != last_jobs[0]:
            last_jobs[0] = cur
            app.request_draw()

    app.set_interval(0.5, _poll_jobs)
    return app


def run_wgpu_poc() -> int:
    try:
        app = build_wgpu_app()
    except ImportError as exc:
        print(
            "textual-wgpu is not installed in this environment.\n"
            "  pip install -e ../textual-wgpu\n"
            f"({exc})",
            file=sys.stderr,
        )
        return 1
    app.run()
    return 0
