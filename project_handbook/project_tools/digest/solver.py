#!/usr/bin/env python3
"""Two-level flexible quota solver (skill v0.9.0, 5 axes x 9 directions).

Usage: python -X utf8 solver.py <workdir>

For every axis, enumerate the achievable (count -> best configuration) table,
then combine the axes under the global day budget.

Objectives, in this lexicographic order:
  1. maximise the number of selected papers with relevance >= 9
  2. maximise direction coverage (directions with real candidates left at 0)
  3. maximise total final score (0.7 * relevance + 0.3 * quality)
  4. maximise the number of papers

Supply bar: relevance >= QUALIFY_REL (5), the project convention recorded in
index.md as "各 direction 的候选池与供给密度（rel>=5 下限后）".

Hard constraints (mirrored by pipeline.py `select`):
  * day total <= 100, every axis <= 35
  * sum(axis over base) <= sum(axis under base)
  * per axis: dir_over <= max(dir_under, axis_surplus)

Skill v0.9.0 specifics:
  * the global allocation is a DP over the day total.  A brute-force product
    over (AXIS_CAP + 1) ** len(AXES) is 36**5 = 60M combinations, which takes
    tens of minutes; the objective (rel9, cov, score, total) is additive
    across axes, so the best partial assignment is kept per reachable total.
  * within a direction, relevance >= 9 papers are sorted ahead of everything
    else (skill hard rule 1: rel >= 9 must always be selected).

Outputs:
  selection_input.json   -- what pipeline.py `select` consumes
  selection_solver.json  -- audit trail (rel>=9 misses, per-direction tables)
"""
from __future__ import annotations

import itertools
import json
import pathlib
import sys
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from digest_common import (AXIS_BASE, AXIS_CAP, AXIS_DIRS, AXES, DAILY_TOTAL,  # noqa: E402
                         DIR_BASE, DIRECTIONS, QUALIFY_REL, work_dir)


def main() -> int:
    w = work_dir()
    scores: dict = {}
    for f in sorted(w.glob("scores_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for k, v in d.items():
            if k in scores:
                raise SystemExit(f"[FATAL] duplicate id across score files: {k}")
            scores[k] = v

    papers = {p["base_id"]: p for p in
              json.loads((w / "raw_papers.json").read_text(encoding="utf-8"))}
    print(f"scored papers: {len(scores)}")

    by_dir: dict[str, list] = defaultdict(list)
    for pid, v in scores.items():
        rel, qual = int(v["relevance"]), int(v["quality"])
        if rel < QUALIFY_REL:
            continue
        by_dir[v["primary"]].append({
            "id": pid, "relevance": rel, "quality": qual,
            "score": round(rel * 0.7 + qual * 0.3, 2),
            "reason": v.get("reason", ""), "dirs": v.get("dirs", []),
            "title": papers.get(pid, {}).get("title", ""),
            # tie-break carrier: a carried-over paper has already been offered a
            # slot in an earlier report, so among equal scores the newer batch
            # wins (see index.md "同分排序" note).
            "pub": papers.get(pid, {}).get("published", ""),
        })
    for d in DIRECTIONS:
        # skill v0.9.0 hard rule 1: relevance >= 9 papers always win their
        # direction, so the rel>=9 block must come first regardless of the
        # final score (a rel9 with low quality can otherwise sort below a
        # rel8 with high quality).
        by_dir[d].sort(key=lambda r: (-(r["relevance"] >= 9), -r["score"],
                                      tuple(-ord(c) for c in r["pub"]), r["id"]))
    print(f"qualifying (rel>={QUALIFY_REL}): {sum(len(v) for v in by_dir.values())}")

    tab: dict[str, list[dict]] = {}
    for d in DIRECTIONS:
        rows = by_dir[d]
        r9 = [r for r in rows if r["relevance"] >= 9]
        nr = [r for r in rows if r["relevance"] < 9]
        pref9 = [0.0]
        for r in r9:
            pref9.append(pref9[-1] + r["score"])
        prefnr = [0.0]
        for r in nr:
            prefnr.append(prefnr[-1] + r["score"])
        seq: list[dict] = []
        for c in range(0, min(len(rows), AXIS_CAP) + 1):
            k9 = min(c, len(r9))
            knr = c - k9
            seq.append({
                "c": c, "rel9": k9,
                "score": round(pref9[k9] + prefnr[knr], 2),
                "cov": 1 if c > 0 else 0,
                "ids": [x["id"] for x in (r9[:k9] + nr[:knr])],
            })
        tab[d] = seq
        print(f"  {d:20s} qual {len(rows):4d}  rel9 {len(r9):3d}  "
              f"rel>=8 {sum(1 for r in rows if r['relevance'] >= 8):3d}")

    axis_best: dict[str, dict[int, dict]] = {}
    for ax in AXES:
        dirs = AXIS_DIRS[ax]
        base_sum = sum(DIR_BASE[d] for d in dirs)
        best: dict[int, dict] = {}
        ranges = [range(0, min(len(by_dir[d]), AXIS_CAP) + 1) for d in dirs]
        for combo in itertools.product(*ranges):
            counts = dict(zip(dirs, combo))
            t = sum(combo)
            if t > AXIS_CAP:
                continue
            dir_over = sum(max(0, counts[d] - DIR_BASE[d]) for d in dirs)
            dir_under = sum(max(0, DIR_BASE[d] - counts[d]) for d in dirs)
            axis_surplus = max(0, t - base_sum)
            if dir_over > max(dir_under, axis_surplus):
                continue
            rel9 = sum(tab[d][counts[d]]["rel9"] for d in dirs)
            cov = sum(tab[d][counts[d]]["cov"] for d in dirs)
            score = round(sum(tab[d][counts[d]]["score"] for d in dirs), 2)
            ids_sorted = sorted(i for d in dirs for i in tab[d][counts[d]]["ids"])
            # deviation from the direction base quotas; used only as a tie-break
            # so that, among equally good splits, the one closest to the skill's
            # "direction base pass" wins (the surplus direction yields the
            # minimum number of slots instead of as many as it can grab).
            dev = sum(abs(counts[d] - DIR_BASE[d]) for d in dirs)
            key = (rel9, cov, score, t)
            cur = best.get(t)
            if cur is None or key > cur["key"] or (
                    key == cur["key"] and (dev, ids_sorted) < (cur["dev"], cur["ids_sorted"])):
                best[t] = {"key": key, "rel9": rel9, "cov": cov, "score": score,
                           "counts": counts, "ids_sorted": ids_sorted, "dev": dev}
        axis_best[ax] = best
        print(f"  == {ax:16s} feasible totals: {sorted(best)}")

    # Global allocation: DP over the axes by day total.
    # A brute-force product over (AXIS_CAP + 1) ** len(AXES) is 36**5 = 60M for
    # skill v0.9.0's 5 axes, which takes tens of minutes.  The objective
    # (rel9, cov, score, total) is additive across axes, so we can keep, for
    # every reachable day total, the best partial assignment and merge one
    # axis at a time.
    # state: total -> {"key": (rel9, cov, score), "parts": [...], "flat", "dev"}
    states: dict[int, dict] = {0: {"key": (0, 0, 0.0), "parts": [], "flat": (), "dev": 0}}
    for ax in AXES:
        best = axis_best[ax]
        nxt: dict[int, dict] = {}
        for total, st in states.items():
            for t, part in best.items():
                nt = total + t
                if nt > DAILY_TOTAL:
                    continue
                key = (st["key"][0] + part["rel9"],
                       st["key"][1] + part["cov"],
                       round(st["key"][2] + part["score"], 2))
                flat = tuple(sorted(st["flat"] + tuple(part["ids_sorted"])))
                dev = st["dev"] + part["dev"]
                cur = nxt.get(nt)
                if cur is None or key > cur["key"] or (
                        key == cur["key"] and (dev, flat) < (cur["dev"], cur["flat"])):
                    nxt[nt] = {"key": key, "parts": st["parts"] + [part],
                               "flat": flat, "dev": dev}
        states = nxt

    best_global = None
    for total, st in states.items():
        key = (st["key"][0], st["key"][1], st["key"][2], total)
        if best_global is None or key > best_global["key"] or (
                key == best_global["key"]
                and (st["dev"], st["flat"]) < (best_global["dev"], best_global["flat"])):
            best_global = {"key": key, "rel9": st["key"][0], "cov": st["key"][1],
                           "score": st["key"][2], "total": total,
                           "totals": {ax: sum(p["counts"].values())
                                      for ax, p in zip(AXES, st["parts"])},
                           "parts": st["parts"], "flat": list(st["flat"]),
                           "dev": st["dev"]}

    assert best_global is not None
    print(f"\nsolution: totals {best_global['totals']}  day total {best_global['total']}  "
          f"rel9 {best_global['rel9']}  coverage {best_global['cov']}  "
          f"score {best_global['score']}")

    selection: dict[str, list] = {}
    audit_dirs: dict[str, dict] = {}
    for ax in AXES:
        part = best_global["parts"][AXES.index(ax)]
        for d in AXIS_DIRS[ax]:
            c = part["counts"][d]
            picked = tab[d][c]
            rows = []
            for pid in picked["ids"]:
                src = next(r for r in by_dir[d] if r["id"] == pid)
                rows.append({"id": pid, "relevance": src["relevance"],
                             "quality": src["quality"], "wild": False})
            rows.sort(key=lambda r: (-(r["relevance"] * 0.7 + r["quality"] * 0.3), r["id"]))
            selection[d] = rows
            missed = [r for r in by_dir[d]
                      if r["relevance"] >= 9 and r["id"] not in picked["ids"]]
            audit_dirs[d] = {
                "base": DIR_BASE[d], "selected": len(rows), "avail": len(by_dir[d]),
                "qualifying": len(by_dir[d]),
                "rel9_avail": sum(1 for r in by_dir[d] if r["relevance"] >= 9),
                "rel8_avail": sum(1 for r in by_dir[d] if r["relevance"] >= 8),
                "rel9_selected": picked["rel9"],
                "min_rel_selected": min((r["relevance"] for r in rows), default=0),
                "rel9_missed": [{"id": r["id"], "score": r["score"], "title": r["title"],
                                 "reason": r["reason"]} for r in missed],
            }

    (w / "selection_input.json").write_text(
        json.dumps({"directions": selection}, ensure_ascii=False, indent=1), encoding="utf-8")
    (w / "selection_solver.json").write_text(json.dumps({
        "totals": best_global["totals"],
        "day_total": best_global["total"],
        "rel9_selected": best_global["rel9"],
        "coverage": best_global["cov"],
        "total_score": best_global["score"],
        "per_direction": audit_dirs,
        "axis_counts": {ax: sum(len(selection[d]) for d in AXIS_DIRS[ax]) for ax in AXES},
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\nper-direction:")
    for d in DIRECTIONS:
        a = audit_dirs[d]
        flag = "  <-- OVER BASE" if a["selected"] > a["base"] else ""
        print(f"  {d:20s} {a['selected']:2d}/{a['base']:2d}  "
              f"rel9 {a['rel9_selected']}/{a['rel9_avail']}  rel8 {a['rel8_avail']}  "
              f"qual {a['qualifying']:4d}  minRel {a['min_rel_selected']}{flag}")
        for m in a["rel9_missed"]:
            print(f"      MISSED rel9 {m['id']} ({m['score']}) {m['title'][:70]}")
    print("\nwrote selection_input.json + selection_solver.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
