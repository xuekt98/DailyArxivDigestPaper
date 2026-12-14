#!/usr/bin/env python3
"""Digest Phase 1 — arXiv scraper + keyword prefilter.

Project tool for the daily arXiv digest. Sequential arxiv calls only, 3s apart
(skill rate limit). Fetches per (category, day) so no category-day is silently
truncated by max_results.

Usage:
  python scrape.py --out <workdir> [--days 20261015] [--days 20261015,20261016]
  python scrape.py --out <workdir> --auto 3   # probe back N days, use newest non-empty

Outputs into <workdir>: raw_papers.json, phase1_listing.md, candidates.json

Why no submittedDate in the query (2026-10-21):
  arXiv's API answers `submittedDate:[... TO ...]` range searches with HTTP 429
  / 503 for this host, while plain `cat:<c>` queries answered normally. The
  range search is therefore done locally: fetch each category sorted by
  submittedDate (descending) and keep the entries whose v1 `published` date
  equals the batch day. The API only exposes announced papers, so a batch day
  is exactly the set of papers whose v1 timestamp falls on it.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone, time as _time
from pathlib import Path

API = "https://export.arxiv.org/api/query"
# arXiv throttles per host, and the throttle is NOT always shared across
# hosts.  On 2026-11-16 the HTTPS export endpoint answered "Rate exceeded."
# (HTTP 429) for every single request while https://arxiv.org/api/query served
# byte-identical payloads.  So rotate through the list on 429 instead of
# giving up, and keep a generous backoff budget: a throttle must never be
# mistaken for a missing batch.
API_BASES = [
    "https://export.arxiv.org/api/query",
    "https://arxiv.org/api/query",
    "http://export.arxiv.org/api/query",
]
_API_PREF = 0
RATE = 5.0
PAGE = 300
# arXiv closes submissions at 14:00 US Eastern and announces at 20:00 ET.
# The announcement arXiv lists under date D therefore holds every paper whose
# v1 `published` timestamp falls between the 14:00-ET deadline on D-1 and the
# 14:00-ET deadline on D -- the batch straddles two UTC calendar days.
# Filtering on the calendar date of `published` alone would silently drop the
# D-1 evening half of every announcement (~21% of the tracked categories on
# the 2026-10-21 listing).
#
# The deadline is NOT a fixed UTC instant: 14:00 ET is 18:00 UTC while Eastern
# is on daylight time (EDT, UTC-4) and 19:00 UTC while it is on standard time
# (EST, UTC-5). Eastern leaves daylight time on the first Sunday of November,
# so from 2026-11-01 onward the cutoff sits one hour later in UTC. The hard
# coded 18:00 the digest used during EDT therefore started missing the final
# hour of every announcement (and duplicated the first hour of the previous
# one) after the 2026-10-31 -> 2026-11-01 transition. `deadline_utc()` below
# resolves the offset per date instead.
NS = {"atom": "http://www.w3.org/2005/Atom"}
CATS = ["cs.CV", "cs.CL", "cs.AI", "cs.LG", "cs.RO",
        "cs.SD", "cs.IR", "eess.AS", "cs.SE", "cs.HC"]


def _us_eastern_is_dst(d: date) -> bool:
    """True when US Eastern is on daylight time (EDT, UTC-4) on date `d`.

    US daylight time runs from the 2nd Sunday of March to the 1st Sunday of
    November. The 14:00-ET submission deadline is never inside the ambiguous
    01:00-03:00 local hour, so the date-level rule is exact for our purpose.
    """
    mar1 = date(d.year, 3, 1)
    nov1 = date(d.year, 11, 1)
    dst_start = mar1 + timedelta(days=(6 - mar1.weekday()) % 7 + 7)
    dst_end = nov1 + timedelta(days=(6 - nov1.weekday()) % 7)
    return dst_start <= d < dst_end


def deadline_utc(d: date) -> datetime:
    """arXiv's submission deadline for date `d`: 14:00 US Eastern, in UTC.

    18:00 UTC during EDT, 19:00 UTC during EST.
    """
    offset = -4 if _us_eastern_is_dst(d) else -5
    return datetime.combine(d, _time(14, 0, 0)) - timedelta(hours=offset)


def fetch(path: str, label: str) -> bytes:
    """GET with arXiv-friendly backoff. 429/503 are throttles, not failures.

    `path` is the query part only; the host is chosen here so a 429 can be
    answered by rotating to another endpoint (see API_BASES).  The host that
    succeeds last is kept for the following requests.
    """
    global _API_PREF
    wait = 15.0
    throttled_in_row = 0
    for attempt in range(1, 21):
        base = API_BASES[_API_PREF % len(API_BASES)]
        url = base + path
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "arxiv-daily-digest/0.2 (daily paper digest)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503):
                raise
            throttled_in_row += 1
            _API_PREF += 1  # rotate to the next host
            if throttled_in_row >= len(API_BASES):
                # every host throttled -> back off before trying the row again
                throttled_in_row = 0
                if attempt >= 19:
                    raise
                print(f"  throttle [{label}] attempt {attempt}: HTTP {exc.code} on all "
                      f"{len(API_BASES)} hosts; sleep {wait:.0f}s", file=sys.stderr)
                time.sleep(wait)
                wait = min(wait * 2, 120)
            else:
                nxt = API_BASES[_API_PREF % len(API_BASES)]
                print(f"  throttle [{label}] attempt {attempt}: HTTP {exc.code} on "
                      f"{base}; rotate -> {nxt}", file=sys.stderr)
                time.sleep(3)
        except Exception as exc:
            if attempt >= 19:
                raise
            print(f"  retry {attempt} [{label}]: {exc}", file=sys.stderr)
            time.sleep(wait)
            wait = min(wait * 2, 120)
    raise RuntimeError("unreachable")


def parse(b: bytes, day: str) -> list[dict]:
    root = ET.fromstring(b)
    out = []
    for e in root.findall("atom:entry", NS):
        rid = e.findtext("atom:id", default="", namespaces=NS)
        aid = rid.split("/")[-1]
        pdf = ""
        for link in e.findall("atom:link", NS):
            if link.get("title") == "pdf":
                pdf = link.get("href", "")
                break
        if not pdf:
            pdf = rid.replace("/abs/", "/pdf/") + ".pdf"
        out.append({
            "arxiv_id": aid, "base_id": aid.split("v")[0],
            "title": " ".join((e.findtext("atom:title", default="", namespaces=NS) or "").split()),
            "abstract": " ".join((e.findtext("atom:summary", default="", namespaces=NS) or "").split()),
            "authors": [" ".join((a.findtext("atom:name", default="", namespaces=NS) or "").split())
                        for a in e.findall("atom:author", NS)],
            "abs_url": rid, "pdf_url": pdf,
            "categories": [c.get("term", "") for c in e.findall("atom:category", NS)],
            "published": e.findtext("atom:published", default="", namespaces=NS),
            "updated": e.findtext("atom:updated", default="", namespaces=NS),
            "batch_day": day,
            "comment": " ".join((e.findtext("arxiv:comment", default="",
                                             namespaces={"arxiv": "http://arxiv.org/schemas/atom"}) or "").split()),
        })
    return out


def url_for(cat: str, start: int = 0, n: int = PAGE) -> str:
    """Query part only -- fetch() prepends the host so it can rotate on 429."""
    query = f"cat:{cat}"
    return (f"?search_query={urllib.parse.quote(query)}"
            f"&sortBy=submittedDate&sortOrder=descending&max_results={n}&start={start}")


def window_bounds(listing_day: str) -> tuple[str, str]:
    """UTC half-open window [lo, hi) of the announcement arXiv lists on `listing_day`.

    `listing_day` is the date arXiv shows on its "new submissions for <date>"
    listing. The corresponding announcement fires the next day and contains v1
    timestamps from the 14:00-ET deadline on `listing_day - 1` up to the
    14:00-ET deadline on `listing_day` -- i.e. 18:00 UTC during EDT and
    19:00 UTC during EST, so the window is not a fixed UTC instant.
    """
    d = datetime.strptime(listing_day, "%Y-%m-%d").date()
    lo = deadline_utc(d - timedelta(days=1))
    hi = deadline_utc(d)
    return lo.strftime("%Y-%m-%dT%H:%M:%SZ"), hi.strftime("%Y-%m-%dT%H:%M:%SZ")


def in_batch(published: str, listing_day: str) -> bool:
    """True when a v1 timestamp falls inside the announcement listed on `listing_day`."""
    lo, hi = window_bounds(listing_day)
    return lo <= published < hi


class Fetcher:
    """Cached page reader: one arXiv call per (category, start)."""

    def __init__(self) -> None:
        self._cache: dict[tuple[str, int], list[dict]] = {}
        self.calls = 0

    def page(self, cat: str, start: int = 0) -> list[dict]:
        key = (cat, start)
        if key not in self._cache:
            rows = parse(fetch(url_for(cat, start), f"{cat}@{start}"), "")
            self._cache[key] = rows
            self.calls += 1
            time.sleep(RATE)
        return self._cache[key]

    def day(self, cat: str, listing_day: str) -> list[dict]:
        """Entries of one category inside the announcement listed on `listing_day`.

        That announcement spans two UTC calendar days: the 14:00-ET deadline on
        the previous day through the 14:00-ET deadline on `listing_day`
        (18:00 UTC during EDT, 19:00 UTC during EST). Papers stamped after that
        deadline belong to the *next* announcement and are excluded here.
        """
        out, start = [], 0
        lo_date = window_bounds(listing_day)[0][:10]
        while True:
            rows = self.page(cat, start)
            if not rows:
                break
            out.extend([r for r in rows if in_batch(r["published"], listing_day)])
            oldest = min(r["published"][:10] for r in rows)
            if len(rows) == PAGE and oldest >= lo_date:
                start += PAGE
                continue
            break
        return out

    def latest_day(self) -> str:
        """Listing date of the newest announced batch.

        The newest v1 timestamp on arXiv always falls before the 14:00-ET
        deadline of its own UTC day (everything from the deadline onwards waits
        for the next announcement), so the calendar date of the newest entry is
        exactly the listing date of the newest batch.
        """
        latest = ""
        for cat in CATS:
            for r in self.page(cat):
                d = r["published"][:10]
                if d > latest:
                    latest = d
        return latest


# --------------------------------------------------------------------------
# Keyword taxonomy. Title hit counts double. Tunes the candidate pools; the
# final per-paper scoring/ranking is still authored per run in render.py.
# --------------------------------------------------------------------------
TRACKS = {
    # ---- skill v0.9.0: 5 axes -----------------------------------------------
    # aigc_3d       = AIGC generation / editing / 3D reconstruction
    #                 (directions: aigc_generation / aigc_editing / recon_3d)
    # rl             = all reinforcement learning, whatever the modality
    #                 (direction: rl_general) -- speech RL excepted
    # llm_mllm       = language models + multimodal models
    #                 (direction: llm_mllm)
    # world_embodied = world models / embodied AI
    #                 (directions: world_model / embodied)
    # duplex_speech  = full-duplex / real-time / streaming speech LMs, TTS
    #                 (directions: duplex_speech_core / speech_rl)
    "aigc_3d": [
        (r"\btext-to-image\b|\bimage synthesis\b|\bimage generation\b", 3),
        (r"\bdiffusion (model|transformer|modeling)\b|\bdiffusion transformer\b|\bmmdit\b", 2),
        (r"\bflow matching\b|\bscore-based\b|\brectified flow\b", 2),
        (r"\btext-to-video\b|\bvideo generation\b|\bvideo synthesis\b|\bvideo diffusion\b", 3),
        (r"\btext-to-3d\b|\bimage-to-3d\b|\b3d generation\b|\b3d asset\b|\b3d scene generation\b", 3),
        (r"\bimage editing\b|\bvideo editing\b|\b3d editing\b|\binpainting\b|\boutpainting\b", 3),
        (r"\bcontrollable generation\b|\binstruction-based editing\b|\bdrag-based\b|\bstylization\b", 2),
        (r"\bpersonaliz\w+|\bsubject-driven\b|\bidentity preservation\b|\bmulti-subject\b", 2),
        (r"\bconsistency model\b|\bdistillation\b|\bone-step\b|\bfew-step\b", 1),
        (r"\b4d generation\b|\bdynamic 3d\b|\b4d reconstruction\b", 2),
        (r"\bautoregressive.*\b(image|video)\b|\bvisual tokenizer\b|\bvideo tokenizer\b", 2),
        (r"\bmotion (generation|synthesis|transfer)\b|\bhuman motion\b|\bmotion customization\b", 1),
        # direction recon_3d - geometry recovered from observations
        (r"\bnerf\b|\bneural radiance field\b|\bnovel view synthesis\b|\bview synthesis\b", 3),
        (r"\b3d gaussian splatting\b|\b3dgs\b|\bgaussian splatting\b", 3),
        (r"\bsurface reconstruction\b|\bmesh reconstruction\b|\bmeshing\b|\b3d reconstruction\b", 3),
        (r"\boccupancy (network|prediction|field)\b|\bsigned distance function\b|\bsdf\b", 2.5),
        (r"\bpoint cloud\b|\bdepth estimation\b|\bmulti-view stereo\b|\bsparse view\b", 2.5),
        (r"\bneural implicit\b|\bobject reconstruction\b|\bscene reconstruction\b", 2.5),
        (r"\bmonocular\b|\bsingle-view reconstruction\b|\bmulti-view reconstruction\b", 2),
    ],
    "rl": [
        (r"\breinforcement learning\b|\bpolicy (gradient|optimization)\b|\bactor[- ]critic\b", 3),
        (r"\brlhf\b|\brlaif\b|\bgrpo\b|\brlvr\b|\bdpo\b|\bconstitutional ai\b", 3),
        (r"\bpreference (optimization|alignment|data)\b|\breward model\w*|\breward modeling\b", 2.5),
        (r"\bprocess reward model\b|\boutcome reward model\b|\bverifiable reward\w*|\brubric\b", 2.5),
        (r"\bq[- ]learning\b|\bbandit\w*\b|\bmarkov decision process\b|\bexploration\b", 2),
        (r"\boffline (rl|reinforcement)\b|\bmodel[- ]based reinforcement learning\b|\bmarl\b", 2),
        (r"\breward hacking\b|\boveroptimiz\w+|\bkl drift\b|\bbest[- ]of[- ]n\b|\brejection sampling\b", 2),
        (r"\bagentic rl\b|\biterative rl\b|\bonline rl\b|\btest[- ]time reinforcement learning\b", 2.5),
        (r"\bdecision transformer\b|\bmulti[- ]agent reinforcement learning\b|\bqmix\b|\bmappo\b", 2.5),
        (r"\bgeneval\b|\bdrawbench\b|\bhpsv2\b|\bpickscore\b|\bimagereward\b", 2),
        (r"\bvlm[- ]as[- ]judge\b|\bvlfeedback\b|\bmmau\b|\brewardbench\b|\bmultimodal (rlhf|grpo|preference)\b", 2.5),
        (r"\bdiffusion[- ]dpo\b|\breward-weighted\b|\bbest[- ]of[- ]n diffusion\b", 2),
        (r"\bvalue (function|estimation)\b|\bcredit assignment\b|\bpolicy iteration\b|\bactor critic\b", 2),
    ],
    "llm_mllm": [
        (r"\blarge language model\w*|\bllm\w*\b|\bdecoder-only\b|\bencoder-decoder\b", 2),
        (r"\bmixture[- ]of[- ]experts\b|\bmoe\b|\bsparse activation\b|\brouting (mechanism|policy)\b", 3),
        (r"\bstate[- ]space model\w*|\bmamba\b|\brwkv\b|\blinear attention\b|\bgqa\b|\bmqa\b|\brope\b", 3),
        (r"\bscaling law\w*|\bpre-?training\b|\bcontinued pre-?training\b|\bemergent abilit\w+", 2),
        (r"\bdata mixture\b|\bdata curation\b|\bdedup\w*|\bsynthetic data\b|\btokenizer\b", 1.5),
        (r"\bsmall language model\w*|\bedge llm\b|\bmultilingual llm\b", 2),
        (r"\bchain[- ]of[- ]thought\b|\bcot\b|\breasoning (model|distillation|trace|scaling)\b", 3),
        (r"\btest[- ]time compute\w*|\binference[- ]time scaling\b|\bself-consistency\b|\bverifier\w*\b", 3),
        (r"\breflection\b|\bself-correction\b|\bcritique\b|\bdeliberation\b", 2),
        (r"\bllm[- ]?(based )?agent\w*|\bagentic\b|\bagentic (workflow|system|pipeline)\b", 3),
        (r"\btool use\b|\btool[- ]augmented\b|\bfunction calling\b|\breact\b", 3),
        (r"\bmulti[- ]agent\b|\bagent[- ]team\w*|\bagent collaboration\b", 2.5),
        (r"\bcode agent\b|\bswe[- ]?bench\b|\bweb agent\b|\bcomputer[- ]use agent\b", 3),
        (r"\bagent memory\b|\bmemory for agents\b|\bself-correct\w+ loop\b|\blong-horizon (task|agent)\b", 2),
        (r"\bquantiz\w+|\bint4\b|\bint8\b|\bfp4\b|\bfp8\b|\bq4\b", 2),
        (r"\bkv[- ]cache\b|\bkey[- ]value cache\b|\bspeculative decoding\b|\bdraft model\b", 3),
        (r"\binference accelerat\w+|\bserving throughput\b|\bmemory[- ]efficient attention\b|\bpruning\b", 2),
        (r"\battention (kernel|mechanism)\b|\bsparse attention\b|\bflashattention\b|\bpagedattention\b", 1.5),
        (r"\blong[- ]context\b|\bcontext (extension|window|compression|lengthening)\b|\bextreme context\b", 3),
        (r"\bin-context learning\b|\bicl\b", 2),
        (r"\brag\b|\bretrieval[- ]augmented\b|\bdense retrieval\b|\bpassage rerank\w*|\bre[- ]ranker\b", 3),
        (r"\bknowledge (editing|injection)\b|\bmodel editing\b|\bcontinual learning\b", 2.5),
        (r"\bhallucinat\w+|\bfactualit\w+|\battribution\b|\bcitation verification\b", 2),
        (r"\bjailbreak\w*|\bguardrail\w*|\bsafety alignment\b|\brefusal\b|\bred[- ]team\w*", 2),
        (r"\bwatermarking\b|\bunlearning\b|\bmemorization\b|\bprivacy\b", 1.5),
        (r"\bcode generation\b|\bprogram synthesis\b|\bcode llm\b|\bprogram-of-thought\b", 2.5),
        (r"\btheorem prov\w+|\bmathematical reasoning\b|\bformal proof\b|\blean\b", 2.5),
        (r"\bllm for (science|research)\b|\bscientific discovery\b|\bmolecular\b", 1),
        (r"\bvision[- ]language model\w*|\bvlm\w*\b|\bmultimodal llm\b|\bmllm\b", 3),
        (r"\bomni[- ]modal\b|\bany-to-any\b|\bvisual encoder\b|\bvision encoder\b", 3),
        (r"\bq[- ]former\b|\bresampler\b|\bconnector\b|\bvisual token\b|\bprojector\b", 2),
        (r"\bvisual instruction tuning\b|\bmultimodal sft\b|\binterleaved (image[- ]text|multimodal)\b", 3),
        (r"\bclip\b|\bsiglip\b|\bvit\b|\bvision transformer\b", 1.5),
        (r"\bimage caption\w+|\bvideo caption\w+|\bcaptioning\b", 2.5),
        (r"\bvqa\b|\bvisual question answer\w+|\bvisual question answering\b", 3),
        (r"\bvisual grounding\b|\breferring expression\b|\bvisual entailment\b|\bimage[- ]text matching\b", 3),
        (r"\bspatial reasoning\b|\bcompositional reasoning\b|\battribute binding\b|\bfine[- ]grained recognition\b", 2.5),
        (r"\bvisual instruction following\b|\bmultimodal reasoning\b|\bmultimodal cot\b", 2.5),
        (r"\bvideo understanding\b|\bvideo[- ]llm\b|\blong video understanding\b|\bvideo[- ]lm\b", 3),
        (r"\bvideo question answer\w+|\bvideo qa\b|\btemporal grounding\b|\bmoment retrieval\b", 3),
        (r"\btemporal localization\b|\begocentric video\b|\bstreaming video\b|\bvideo agent\b", 2.5),
        (r"\bgui agent\b|\bscreen understanding\b|\bmobile gui\b|\bscreenshot agent\b", 3),
        (r"\bcomputer[- ]use\b|\bmultimodal web agent\b|\bweb[- ]ui\b", 2),
        (r"\bdocument (understanding|vqa)\b|\bchart understanding\b|\binfographic\b|\bocr\b|\btable recognition\b", 2.5),
    ],
    "duplex_speech": [
        (r"\bduplex\b|\bhalf-duplex\b|\bfull-duplex\b|\bturn-taking\b|\bbarge-in\b|\bfloor control\b", 3.5),
        (r"\bspeech-to-speech\b|\bs2s\b|\bspoken dialogue\b|\bvoice agent\b|\bvoice assistant\b", 3),
        (r"\baudio (llm|language model|foundation model)\b|\bspeech (llm|language model)\b", 3),
        (r"\blarge audio model\b|\bomni-modal\b|\bmulti-modal audio\b|\bmulti-modal llm\b|\bvisual llm\b|\blalm\b", 2),
        (r"\bstreaming (speech|audio|tts)\b|\bstream\w*\b.{0,40}\b(asr|speech recogn\w+|transducer)\b", 3),
        (r"\breal-time speech\b|\blow-latency speech\b|\binterruptible\b", 3),
        (r"\b(tts|text-to-speech|speech synthesis)\b|\bvoice (cloning|conversion|design)\b", 2.5),
        (r"\bneural audio codec\b|\bspeech codec\b|\bvocoder\b|\bprosod\w+|\bspeech emotion\b", 2.5),
        (r"\bspeech (understanding|instruction|recognition|translation|tokeniz\w+)\b|\basr\b|\bwhisper\b", 2),
        (r"\b(listening|hearing|auditory)\b|\bspeech dataset\b|\baudio dataset\b|\bparalinguistic\b", 1.5),
        # direction speech_rl - RL on speech / audio models
        (r"(?s)\b(reinforcement learning|rlhf|grpo|rlaif|rlvr|dpo|ipo|kto|orpo|policy optimization|reward model\w*)\b"
         r".{0,120}?\b(speech|audio|tts|voice|spoken|asr)\b", 4),
        (r"(?s)\b(speech|audio|tts|voice|spoken|asr)\b.{0,120}?"
         r"\b(reinforcement learning|rlhf|grpo|rlaif|rlvr|dpo|reward model\w*|preference optimiz\w+)\b", 4),
    ],
    "world_embodied": [
        (r"\bworld model\w*\b|\bjepa\b|\bdreamer\w*\b|\blatent dynamics\b", 3),
        (r"\bneural simulator\b|\blearned simulator\b|\bgenerative simulator\b|\bvideo prediction\b", 3),
        (r"\bworld action model\b|\bworld-action model\b|\baction-conditioned\b|\bplanning with world model\b", 3),
        (r"\bembodied\b|\brobot\w*\b|\bhumanoid\b|\bmanipulat\w+\b|\bgrasp\w*\b|\bdexterous\b", 2),
        (r"\bvla\b|\bvision-language-action\b|\bnavigation\b|\blocomo(tion|otion)\b|\bwhole-body\b", 2.5),
        (r"\bquadruped\b|\bdrone\b|\buav\b|\bmanipulator\b|\brobot arm\b|\bmobile manipulation\b", 2),
        (r"\btactile\b|\bvisuotactile\b|\bpropriocept\w+\b|\bforce (feedback|control)\b", 2),
        (r"\bsim-to-real\b|\bsim2real\b|\bdomain randomization\b|\bembodied (ai|agent|question|reasoning)\b", 2),
        (r"\bhousehold\b|\bpolicy (learning|optimization|distillation)\b|\bdiffusion polic\w+\b|\baction chunk\w*\b", 2),
        (r"\bplanning\b|\btrajectory (prediction|optimization)\b|\bteleoperat\w+\b", 1.5),
    ],
}

OFF = re.compile(
    r"\bmedical imag|\bclinical\b|\bdiagnos|\bsepsis|\btumor\b|\bradiolog|\bprotein|\bmolecul"
    r"|\bdrug\b|\bgenom|\bneurosurg|\bremote sensing|\bsar image|\bsatellite|\bhyperspectral"
    r"|\bnetwork traffic\b|\bmalware\b|\bphishing\b|\bfinancial\b|\bstock\b|\beeg\b|\bfraud\b",
    re.I)


def write_outputs(work: Path, papers: list[dict], days: list[str], per_day: dict) -> None:
    (work / "raw_papers.json").write_text(json.dumps(papers, ensure_ascii=False, indent=1), encoding="utf-8")
    esc = lambda s: s.replace("|", "\\|")
    label = days[0] if len(days) == 1 else f"{days[0]}..{days[-1]}"
    L = [f"# Phase 1 - arxiv Listing ({label} listing date)", "", f"Count: {len(papers)}", "",
         "| arxiv_id | title | authors | categories | abs_url | pdf_url |",
         "| --- | --- | --- | --- | --- | --- |"]
    for p in papers:
        a = ", ".join(p["authors"][:3]) + (" et al." if len(p["authors"]) > 3 else "")
        L.append(f"| {p['arxiv_id']} | {esc(p['title'])} | {esc(a)} | "
                 f"{esc(', '.join(p['categories']))} | {esc(p['abs_url'])} | {esc(p['pdf_url'])} |")
    (work / "phase1_listing.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    bounds = {d: window_bounds(d) for d in days}
    (work / "window.json").write_text(json.dumps(
        {"listing_days": days, "utc_windows": bounds, "per_day_raw": per_day,
         "unique_total": len(papers)}, indent=1), encoding="utf-8")


def prefilter(work: Path, papers: list[dict]) -> None:
    pools = {t: [] for t in TRACKS}
    for p in papers:
        ti, al = p["title"], p["title"] + " " + p["abstract"]
        if OFF.search(ti):
            continue
        for t, kws in TRACKS.items():
            s = 0.0
            for pat, w in kws:
                if re.search(pat, ti, re.I):
                    s += w * 2
                elif re.search(pat, al, re.I):
                    s += w
            if s > 0:
                pools[t].append({"base_id": p["base_id"], "title": ti, "score": round(s, 1),
                                 "categories": p["categories"]})
    for t in pools:
        pools[t].sort(key=lambda x: -x["score"])
    (work / "candidates.json").write_text(json.dumps(pools, ensure_ascii=False, indent=1), encoding="utf-8")
    print("pools:", {t: len(v) for t, v in pools.items()})
    for t in TRACKS:
        print(f"\n=== {t} top 16 ===")
        for x in pools[t][:16]:
            print(f"  {x['score']:5.1f} {x['base_id']:12s} {x['title'][:88]}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="workdir under codex_temp/")
    ap.add_argument("--days", help="comma-separated arXiv listing dates (YYYYMMDD)")
    ap.add_argument("--auto", type=int, help="probe back N days, use newest non-empty day")
    ap.add_argument("--top", type=int, default=16)
    args = ap.parse_args()
    work = Path(args.out)
    work.mkdir(parents=True, exist_ok=True)

    fetcher = Fetcher()

    if args.days:
        days = []
        for d in (x.strip() for x in args.days.split(",") if x.strip()):
            # accept YYYYMMDD or YYYY-MM-DD; the value is the arXiv *listing*
            # date, i.e. the date arXiv shows on its "new submissions" page
            d = d.replace("-", "")
            if len(d) != 8 or not d.isdigit():
                raise SystemExit(f"bad --days value: {d!r} (expected YYYYMMDD)")
            days.append(f"{d[:4]}-{d[4:6]}-{d[6:]}")
    else:
        today = datetime.now(timezone.utc)
        newest = fetcher.latest_day()
        print(f"[probe] newest announced listing day = {newest}", file=sys.stderr)
        if not newest:
            print("[probe] no announced batch found", file=sys.stderr)
            return 1
        days = [newest]
        lag = (today - datetime.strptime(newest, "%Y-%m-%d").replace(tzinfo=timezone.utc)).days
        lo, hi = window_bounds(newest)
        print(f"[probe] using listing day {newest} (UTC window {lo} .. {hi})", file=sys.stderr)

    merged, per_day = {}, {}
    for day in days:
        n0 = 0
        for cat in CATS:
            rows = fetcher.day(cat, day)
            n0 += len(rows)
            for r in rows:
                k = r["base_id"]
                if k in merged:
                    merged[k]["categories"] = sorted(set(merged[k]["categories"]) | set(r["categories"]))
                else:
                    r["categories"] = sorted(r["categories"])
                    merged[k] = r
            print(f"  [fetch] {day}/{cat}: {len(rows)}", file=sys.stderr)
        per_day[day] = n0
        print(f"[fetch] {day}: {n0} raw, merged {len(merged)}", file=sys.stderr)

    papers = sorted(merged.values(), key=lambda p: p["arxiv_id"], reverse=True)
    write_outputs(work, papers, days, per_day)
    from collections import Counter
    c = Counter(x for p in papers for x in p["categories"])
    print(f"\nTOTAL {len(papers)} unique | days {days} | arxiv calls {fetcher.calls}")
    print("per-day raw:", per_day)
    print("cats:", dict(c.most_common(10)))
    prefilter(work, papers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
