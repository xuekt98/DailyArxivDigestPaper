#!/usr/bin/env python3
"""Shared helpers for the daily arXiv digest run (authoritative copy).

This is the **checked-in** source of truth for the skill v0.9.0 quota
constants.  `codex_temp/_tools/common.py` is only a thin shim that re-exports
everything from here, so the caliber never lives in a gitignored folder.

Every script takes the work directory as argv[1] (default: the newest
codex_temp/<date> folder) and keeps the per-run data there.
"""
from __future__ import annotations

import json
import pathlib

# repo root = digest/ -> project_tools/ -> project_handbook/ -> <repo>
REPO = pathlib.Path(__file__).resolve().parents[3]
TOOLS = REPO / "codex_temp" / "_tools"

# ---------------------------------------------------------------------------
# skill v0.9.0: 5 axes x 9 directions, 100 papers per day
# ---------------------------------------------------------------------------
AXES = ["aigc_3d", "rl", "llm_mllm", "world_embodied", "duplex_speech"]
AXIS_BASE = {"aigc_3d": 30, "rl": 21, "llm_mllm": 22,
             "world_embodied": 18, "duplex_speech": 9}
DIR_BASE = {"aigc_generation": 18, "aigc_editing": 5, "recon_3d": 7,
            "rl_general": 21, "llm_mllm": 22,
            "world_model": 7, "embodied": 11,
            "duplex_speech_core": 6, "speech_rl": 3}
AXIS_DIRS = {
    "aigc_3d": ["aigc_generation", "aigc_editing", "recon_3d"],
    "rl": ["rl_general"],
    "llm_mllm": ["llm_mllm"],
    "world_embodied": ["world_model", "embodied"],
    "duplex_speech": ["duplex_speech_core", "speech_rl"],
}
DIRECTIONS = [d for a in AXES for d in AXIS_DIRS[a]]
DIR_AXIS = {d: a for a, ds in AXIS_DIRS.items() for d in ds}
DAILY_TOTAL = 100
AXIS_CAP = 35
# project convention (index.md "各 direction 的候选池与供给密度（rel>=5 下限后）"):
# relevance <= 4 is out of range and never becomes supply.
QUALIFY_REL = 5
# skill v0.9.0 arXiv categories (old 8 + cs.SE + cs.HC)
CATS = ["cs.CV", "cs.CL", "cs.AI", "cs.LG", "cs.RO",
        "cs.SD", "cs.IR", "eess.AS", "cs.SE", "cs.HC"]


def work_dir(argv: list[str] | None = None) -> pathlib.Path:
    """Resolve the run's work directory.

    argv[1] if given, else the newest codex_temp/<YYYY-MM-DD> folder that is
    not _tools and not a bare file.
    """
    argv = argv if argv is not None else __import__("sys").argv
    if len(argv) > 1 and argv[1]:
        return pathlib.Path(argv[1]).resolve()
    cands = [p for p in (REPO / "codex_temp").iterdir()
             if p.is_dir() and not p.name.startswith("_")]
    if not cands:
        raise SystemExit("no codex_temp/<date> work dir found")
    return sorted(cands, key=lambda p: p.name)[-1]


def load_scores(w: pathlib.Path) -> dict:
    out: dict = {}
    for f in sorted(w.glob("scores_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for k, v in d.items():
            if k in out:
                raise SystemExit(f"[FATAL] duplicate id across score files: {k}")
            out[k] = v
    return out
