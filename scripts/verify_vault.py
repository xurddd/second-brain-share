#!/usr/bin/env python3
"""Zero-dependency structural verifier for Second Brain (01-99 domain architecture).

Read-only: inspects wikilinks, anchors, frontmatter schema, task WIP limits,
domain/folder consistency, and normalized area consistency without external packages.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path

VALID_SCOPES = {"study", "work", "personal"}
VALID_STATES = {
    "source": ("source_status", {"pending", "in_progress", "paused", "consulted", "completed"}),
    "knowledge": (
        "learning_status",
        {"unassessed", "in_progress", "self_reported", "demonstrated"},
    ),
    "project": ("project_status", {"idea", "active", "paused", "closed"}),
    "task": ("status", {"in_focus", "todo", "waiting", "done", "dropped"}),
}
VALID_PRIORITIES = {"P1", "P2", "P3"}
VALID_INTENT = {"reference", "learn"}
MAX_FOCUS_TASKS = 3

# Maps (top_folder, subfolder) -> expected `type`
TYPED_BUCKETS: dict[tuple[str, str], str] = {
    ("01 Professional", "Projects"): "project",
    ("01 Professional", "Tasks"): "task",
    ("02 Personal", "Projects"): "project",
    ("02 Personal", "Ideas"): "project",
    ("02 Personal", "Tasks"): "task",
    ("03 Learning", "Knowledge"): "knowledge",
    ("03 Learning", "Sources"): "source",
}


def expected_type_for_path(rel: Path) -> str | None:
    if len(rel.parts) >= 3:
        return TYPED_BUCKETS.get((rel.parts[0], rel.parts[1]))
    return None


def strip_quotes(value: str) -> str:
    text = value.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        return text[1:-1].strip()
    return text


def normalize_key(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_like = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[\s_\-]+", " ", ascii_like).strip().casefold()


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, list[str]]:
    """Parse flat YAML frontmatter supporting inline and multiline lists."""
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        return None, []
    raw_fm = match.group(1)
    props: dict[str, object] = {}
    duplicates: list[str] = []
    current_list_key: str | None = None

    for line in raw_fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        list_item = re.match(r"^\s+-\s+(.*)$", line)
        if list_item and current_list_key is not None:
            item = strip_quotes(list_item.group(1))
            val = props[current_list_key]
            if isinstance(val, list):
                val.append(item)
            continue

        kv = re.match(r"^([a-zA-Z0-9_]+):(?:\s*(.*))?$", line)
        if not kv:
            current_list_key = None
            continue

        key = kv.group(1)
        raw_val = (kv.group(2) or "").strip()
        if key in props:
            duplicates.append(key)

        if raw_val == "":
            props[key] = []
            current_list_key = key
        elif raw_val.startswith("[") and raw_val.endswith("]"):
            inner = raw_val[1:-1].strip()
            props[key] = [strip_quotes(x) for x in inner.split(",") if x.strip()] if inner else []
            current_list_key = None
        else:
            props[key] = strip_quotes(raw_val)
            current_list_key = None

    for key in list(props.keys()):
        if key not in ("areas", "aliases", "tags", "cssclasses") and props[key] == []:
            props[key] = ""

    return props, duplicates


def extract_headings(text: str) -> set[str]:
    body = re.sub(r"```.*?```|<!--.*?-->", "", text, flags=re.DOTALL)
    headings = set()
    for match in re.finditer(r"^#{1,6}\s+(.+?)\s*$", body, re.MULTILINE):
        headings.add(match.group(1).strip().casefold())
    return headings


def extract_base_views(text: str) -> set[str]:
    views = set()
    for match in re.finditer(r"^\s+name:\s*(.+?)\s*$", text, re.MULTILINE):
        views.add(strip_quotes(match.group(1)).casefold())
    return views


def parse_iso_date(raw: object) -> date | None:
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        return date.fromisoformat(strip_quotes(raw))
    except ValueError:
        return None


def strip_non_navigable(text: str) -> str:
    without_fences = re.sub(r"```.*?```|<!--.*?-->", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", without_fences)


def resolve_wikilink(target: str, root: Path, by_name: dict[str, list[Path]]) -> list[Path]:
    exact = root / target
    hits = [p for p in (exact, Path(f"{exact}.md")) if p.is_file()]
    if hits:
        return hits
    if "/" not in target:
        return by_name.get(Path(target).stem.casefold(), [])
    return []


def verify(root: Path) -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []

    all_files = [
        p
        for p in root.rglob("*")
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(root).parts)
    ]

    by_name: dict[str, list[Path]] = defaultdict(list)
    for p in all_files:
        by_name[p.stem.casefold()].append(p)

    md_files = [p for p in all_files if p.suffix == ".md"]
    headings_cache: dict[Path, set[str]] = {}
    base_views_cache: dict[Path, set[str]] = {}

    project_entries: set[str] = set()
    parsed_notes: dict[Path, tuple[dict[str, object] | None, str]] = {}

    for p in md_files:
        txt = p.read_text(encoding="utf-8")
        fm, _ = parse_frontmatter(txt)
        parsed_notes[p] = (fm, txt)
        rel = p.relative_to(root)
        if expected_type_for_path(rel) == "project" and fm and fm.get("role") != "application":
            project_entries.add(p.stem.casefold())

    area_variants: dict[str, set[str]] = defaultdict(set)
    focus_tasks: list[Path] = []

    for p in md_files:
        rel = p.relative_to(root)
        is_template = rel.parts[:2] == ("99 System", "Templates")
        fm, txt = parsed_notes[p]

        body = strip_non_navigable(txt)
        for raw in re.findall(r"!?\[\[([^\]]+)\]\]", body):
            target_part = re.split(r"\\?\|", raw, maxsplit=1)[0].strip()
            if "#" in target_part:
                target, anchor = target_part.split("#", 1)
            else:
                target, anchor = target_part, ""

            if not target:
                if anchor and not anchor.startswith("^"):
                    local_headings = headings_cache.setdefault(p, extract_headings(txt))
                    if anchor.strip().casefold() not in local_headings:
                        errors.append(f"{rel}: broken same-file anchor: #{anchor}")
                continue

            hits = resolve_wikilink(target, root, by_name)
            if len(hits) != 1:
                kind = "ambiguous" if hits else "broken"
                errors.append(f"{rel}: {kind} link: {target}")
            elif anchor and not anchor.startswith("^"):
                dest = hits[0]
                if dest.suffix == ".md":
                    dest_headings = headings_cache.setdefault(
                        dest, extract_headings(dest.read_text(encoding="utf-8"))
                    )
                    if anchor.strip().casefold() not in dest_headings:
                        errors.append(f"{rel}: broken anchor: {target}#{anchor}")
                elif dest.suffix == ".base":
                    dest_views = base_views_cache.setdefault(
                        dest, extract_base_views(dest.read_text(encoding="utf-8"))
                    )
                    if anchor.strip().casefold() not in dest_views:
                        errors.append(f"{rel}: missing Base view: {target}#{anchor}")

        if not is_template and "{{" in body:
            errors.append(f"{rel}: unresolved template variables")

        expected_type = expected_type_for_path(rel)
        if expected_type is None:
            if len(rel.parts) == 2 and rel.parts[0] in ("01 Professional", "02 Personal", "03 Learning"):
                warnings.append(f"{rel}: loose note at root of {rel.parts[0]}/; place inside a subfolder")
            continue

        fm_fresh, duplicates = parse_frontmatter(txt)
        if fm_fresh is None:
            errors.append(f"{rel}: missing frontmatter")
            continue
        if duplicates:
            errors.append(f"{rel}: duplicate properties: {', '.join(duplicates)}")

        if fm_fresh.get("type") != expected_type:
            errors.append(f"{rel}: type must be {expected_type}")

        created_d = parse_iso_date(fm_fresh.get("created"))
        updated_d = parse_iso_date(fm_fresh.get("updated"))
        if created_d is None:
            errors.append(f"{rel}: created is not a valid ISO date")
        if updated_d is None:
            errors.append(f"{rel}: updated is not a valid ISO date")
        if created_d and updated_d and created_d > updated_d:
            errors.append(f"{rel}: updated ({updated_d}) is earlier than created ({created_d})")

        state_key, valid_values = VALID_STATES[expected_type]
        if fm_fresh.get(state_key) not in valid_values:
            errors.append(f"{rel}: invalid {state_key} ({fm_fresh.get(state_key)!r})")

        if expected_type in ("source", "knowledge", "project"):
            areas = fm_fresh.get("areas")
            if not isinstance(areas, list):
                errors.append(f"{rel}: missing areas list")
            else:
                for area in areas:
                    area_variants[normalize_key(area)].add(area)

        if expected_type == "knowledge":
            if fm_fresh.get("intent") not in VALID_INTENT:
                errors.append(f"{rel}: invalid intent ({fm_fresh.get('intent')!r})")
            raw_ev = fm_fresh.get("last_evidence", "")
            if raw_ev != "" and parse_iso_date(raw_ev) is None:
                errors.append(f"{rel}: last_evidence is not a valid ISO date")
            if fm_fresh.get("learning_status") == "demonstrated":
                if not re.search(r"^## Learning Evidence\s*$", txt, re.MULTILINE):
                    errors.append(f"{rel}: demonstrated without '## Learning Evidence' section")
                if raw_ev == "":
                    warnings.append(f"{rel}: demonstrated without last_evidence date")

        if expected_type == "project":
            scope = fm_fresh.get("scope")
            if scope not in VALID_SCOPES:
                errors.append(f"{rel}: invalid scope ({scope!r})")
            else:
                if rel.parts[0] == "01 Professional" and scope != "work":
                    errors.append(
                        f"{rel}: project in 01 Professional/ must have scope: work (got {scope!r})"
                    )
                elif rel.parts[0] == "02 Personal" and scope == "work":
                    errors.append(f"{rel}: project in 02 Personal/ cannot have scope: work")
                if fm_fresh.get("role") != "application":
                    in_ideas = rel.parts[:2] == ("02 Personal", "Ideas")
                    proj_status = fm_fresh.get("project_status")
                    if in_ideas and proj_status != "idea":
                        warnings.append(
                            f"{rel}: project in 02 Personal/Ideas/ has project_status: {proj_status!r}; move to 02 Personal/Projects/"
                        )
                    elif rel.parts[:2] == ("02 Personal", "Projects") and proj_status == "idea":
                        warnings.append(
                            f"{rel}: personal/study idea outside 02 Personal/Ideas/"
                        )
            if fm_fresh.get("role") == "application":
                parent_proj = str(fm_fresh.get("project", "")).strip()
                if not parent_proj:
                    errors.append(f"{rel}: application note missing project property")
                elif parent_proj.casefold() not in project_entries:
                    errors.append(f"{rel}: referenced project does not exist ({parent_proj})")

        if expected_type == "task":
            if fm_fresh.get("priority") not in VALID_PRIORITIES:
                errors.append(f"{rel}: invalid priority ({fm_fresh.get('priority')!r})")
            scope = fm_fresh.get("scope")
            if scope not in VALID_SCOPES:
                errors.append(f"{rel}: invalid scope ({scope!r})")
            else:
                if rel.parts[0] == "01 Professional" and scope != "work":
                    errors.append(
                        f"{rel}: task in 01 Professional/Tasks/ must have scope: work (got {scope!r})"
                    )
                elif rel.parts[0] == "02 Personal" and scope == "work":
                    errors.append(f"{rel}: task in 02 Personal/Tasks/ cannot have scope: work")
            raw_done_flag = fm_fresh.get("done", "")
            done_flag: bool | None = None
            if raw_done_flag != "":
                norm_done = str(raw_done_flag).strip().casefold()
                if norm_done == "true":
                    done_flag = True
                elif norm_done == "false":
                    done_flag = False
                else:
                    errors.append(f"{rel}: done must be boolean true/false ({raw_done_flag!r})")
            raw_due = fm_fresh.get("due_date", "")
            if raw_due != "" and parse_iso_date(raw_due) is None:
                errors.append(f"{rel}: due_date is not a valid ISO date")
            raw_done = fm_fresh.get("completed_at", "")
            if raw_done != "" and parse_iso_date(raw_done) is None:
                errors.append(f"{rel}: completed_at is not a valid ISO date")
            status = fm_fresh.get("status")
            if done_flag is True and status != "done":
                warnings.append(
                    f"{rel}: manually ticked done: true; needs reconciliation to status: done and completed_at"
                )
            elif status == "done" and done_flag is False:
                warnings.append(f"{rel}: status: done but done: false")
            if status == "done" and raw_done == "":
                warnings.append(f"{rel}: done task missing completed_at date")
            if status == "in_focus" and done_flag is not True:
                focus_tasks.append(rel)

    if len(focus_tasks) > MAX_FOCUS_TASKS:
        warnings.append(
            f"WIP limit exceeded: {len(focus_tasks)} tasks in_focus (max {MAX_FOCUS_TASKS}): "
            + ", ".join(str(p) for p in focus_tasks)
        )

    for norm_area, variants in sorted(area_variants.items()):
        if len(variants) > 1:
            warnings.append(f"Inconsistent area variants ({norm_area}): {', '.join(sorted(variants))}")

    for name, paths in by_name.items():
        notes = [p for p in paths if p.suffix == ".md" and expected_type_for_path(p.relative_to(root)) is not None]
        if len(notes) > 1:
            warnings.append("Duplicate title: " + ", ".join(str(p.relative_to(root)) for p in notes))

    return errors, warnings, len(md_files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors, warnings, count = verify(args.root.resolve())
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARNING:", item)
    print(
        f"{count} notes checked; {len(errors)} errors; {len(warnings)} warnings. "
        "Does not validate factual accuracy or visual rendering in Obsidian."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
