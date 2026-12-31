"""Offline reproduction and structural cross-checks for the public editions."""
import argparse
import ast
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LANGS = {"en": "", "ko": ".ko", "ja": ".ja", "es": ".es", "pt-br": ".pt-BR"}
LABELS = ("English", "한국어", "日本語", "Español", "Português (Brasil)")
EDITIONS = tuple(f"README{suffix}.md" for suffix in LANGS.values())
PANEL = "examples/04-panel"
COMPARISON = "studies/04-06"
INDEXED = ("31-restoration", "34-transition", "49-preconditions", "rounding")
TARGETS = {
    "31-restoration": [[f"/rows/{2*i}", f"/rows/{2*i+1}"] for i in range(3)],
    "34-transition": [["/counts", "/sql"], ["/rows", "/zero_one", "/by_value"], ["/cases/0", "/cases/1"]],
    "rounding": [["/evidence/occurrences", "/evidence/distinct", "/evidence/history_digest"],
                 ["/support"], ["/arithmetic/columns", "/arithmetic/series_sha256", "/arithmetic/probes"]],
    "49-preconditions": [["/cases/16", "/cases/38"], ["/aggregate/allow", "/aggregate/reject"], ["/transfer"]],
}
EXAMPLES = ("examples/02-evidence", "examples/03-corrections", PANEL)
SERIES = "studies/67-75"
SERIES_FIELDS = {
    "67": ("profiles/0", "profiles/1"),
    "68": ("contexts/0", "contexts/1"),
    "69": ("counts", "rows"),
    "70": ("totals", "grouped"),
    "70-cost": ("histogram", "pivot", "expanded"),
    "71": ("classes", "withdraw_A"),
    "72": ("groups", "controls"),
    "73": ("totals", "examples"),
    "74": ("counts", "rule_rejections"),
    "75": ("known", "examples", "controls"),
}
GROUPS = (*EXAMPLES, COMPARISON, *("studies/" + name for name in INDEXED), SERIES)
DISCUSSIONS = ("docs/philosophy", "cases", "cases/01")
GUIDES = (*GROUPS, *DISCUSSIONS)


def series_index():
    folder = Path(SERIES)
    spec = parse(folder / "claims.json")
    require(type(spec["schema"]) is int and spec["schema"] == 1 and spec["study"] == folder.name
            and spec["entry"] == "check.py" and spec["source"] == "synthetic", SERIES)
    files = {p.relative_to(ROOT / folder).as_posix() for p in (ROOT / folder).rglob("*")
             if p.is_file() and p.suffix in (".py", ".sql")}
    require(set(spec["checksums"]) == files | {"results.json"}, SERIES)
    for name, pin in spec["checksums"].items():
        require(sha(folder / name) == pin, name)
    data = parse(folder / "results.json")
    require(set(data) == set(SERIES_FIELDS), SERIES)
    count = 0
    for claim, (key, suffixes) in zip(spec["claims"], SERIES_FIELDS.items(), strict=True):
        program = "policies.py" if key in ("67", "68") else f"study-{key}/check.py"
        if key == "70-cost":
            program = "study-70-cost/compare.py"
        paths = [f"/{key}/{tail}" for tail in suffixes]
        require(claim == {"id": key, "expected_paths": paths, "program": program}, key)
        require(program in files and all(pointer(data, p) is not None for p in paths), key)
        count += len(paths)
    print(f"67-75: {len(spec['claims'])} entries, {count} result pointers")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def sha(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def unique(items):
    data = {}
    for name, value in items:
        require(name not in data, "Duplicate JSON key")
        data[name] = value
    return data


def parse(name):
    return json.loads(read(name), object_pairs_hook=unique)


def pointer(data, path):
    require(path.startswith("/") and not re.search(r"~(?![01])", path), path)
    for part in path[1:].split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        if isinstance(data, list):
            require(re.fullmatch("0|[1-9][0-9]*", key), path)
            data = data[int(key)]
        else:
            require(isinstance(data, dict) and key in data, path)
            data = data[key]
    return data


def indexes():
    columns = "version claim_id module input assumptions expected limitation source execute sha256".split()
    ids = set()
    for index in ("examples/claims.tsv", PANEL + "/claims.tsv"):
        rows = csv.DictReader(read(index).splitlines(), delimiter="\t")
        require(rows.fieldnames == columns, index)
        for row in rows:
            require(None not in row and all(v and v.strip() for v in row.values()), index)
            cid = row["claim_id"]
            require(cid not in ids and row["version"] == "1", cid)
            ids.add(cid)
            source = row["source"]
            folder = dict(zip(("02", "03", "04"), EXAMPLES))[cid.split(".")[0]]
            require(str(Path(source).parent.as_posix()) == folder, cid)
            require(sha(source) == row["sha256"], source)
            module = row["module"]
            expected = f"python -B {folder}/check.py"
            if folder == PANEL:
                require(source == f"{PANEL}/{module}", cid)
                if cid in ("04.3", "04.4"):
                    expected += " --full"
                if cid == "04.6":
                    expected = f"python -B {PANEL}/crosscheck.py"
                if cid == "04.7":
                    expected = f"python -B {PANEL}/report.py"
            else:
                names = {f.name for f in ast.parse(read(source)).body if isinstance(f, ast.FunctionDef)}
                require(source == folder + "/check.py" and module in names, cid)
            require(row["execute"] == expected, cid)
    require(ids == {f"{k}.{i+1}" for k, n in (("02", 3), ("03", 4), ("04", 7))
                    for i in range(n)}, "Incomplete example index")
    paths = 0
    for name in INDEXED:
        folder = Path("studies") / name
        spec = parse(folder / "claims.json")
        require(type(spec["schema"]) is int and spec["schema"] == 1 and spec["source"] == "synthetic"
                and spec["study"] == name and spec["entry"] == "check.py", name)
        files = {p.name for p in (ROOT / folder).iterdir() if p.suffix in (".py", ".sql")}
        if name == "rounding":
            files |= {"counts.R", "counts.jl"}
            require(spec["source_reference"]["displayed_percentages"] ==
                    [[2004, 56, 69], [2005, 60, 70], [2006, 50, 72]], "Display inputs")
            require(spec["source_reference"]["synthetic_cohort_per_year"] == 200
                    and spec["source_reference"]["corrections_in_first_year"] == 12, name)
        require(set(spec["checksums"]) == files | {"results.json"}, name)
        for target, pin in spec["checksums"].items():
            require(sha(folder / target) == pin, target)
        result = parse(folder / "results.json")
        claims = spec["claims"]
        require([c["id"] for c in claims] == [name.split("-", 1)[0] + "." + str(i) for i in (1, 2, 3)], name)
        seen = set()
        for claim, targets in zip(claims, TARGETS[name], strict=True):
            require(claim["expected_paths"] == targets, claim["id"])
            for path in claim["expected_paths"]:
                require(path not in seen and pointer(result, path) is not None, path)
                seen.add(path)
        paths += len(seen)
    print(f"{len(ids)} example claims, {len(INDEXED)} result indexes, {paths} result pointers")


def language_menu(path, targets):
    menu = next((s for s in read(path).splitlines() if "English" in s and "한국어" in s), "")
    menu = menu.replace("Português do Brasil", "Português (Brasil)")
    items = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", menu)
    require(items == list(zip(LABELS, targets, strict=True)), f"Language menu: {path}")


def document_routes():
    columns = "document_id ko en ja es pt-BR claims_or_input local_check group".split()
    rows = csv.DictReader(read("documents.tsv").splitlines(), delimiter="\t")
    require(rows.fieldnames == columns, "Unexpected documents.tsv columns")
    pending = set(GUIDES)
    for row in rows:
        folder = row["document_id"]
        require(folder in pending, f"Unknown or duplicate document: {folder}")
        pending.remove(folder)
        for col in columns[1:6]:
            expected = f"{folder}/README{LANGS[col.lower()]}.md"
            require(row[col] == expected, f"documents.tsv {col}: expected {expected}")
    require(not pending, f"Missing documents.tsv entries: {sorted(pending)}")


def reader_routes():
    base = "https://metasociology.github.io/wom/cases/01/"
    cited_sections = None
    for suffix in LANGS.values():
        lang = suffix.lstrip(".") or "en"
        page = "index.html" if lang == "en" else f"{lang}.html"
        target = ROOT / "cases/01/reader" / page
        require(target.is_file() and not target.is_symlink(), f"Missing reader: {page}")
        with target.open(encoding="utf-8") as stream:
            require(f'<html lang="{lang}"' in stream.read(256), f"Reader language: {page}")
        for doc in ("README", "INDEX", "cases/README", "cases/01/README"):
            path = f"{doc}{suffix}.md"
            links = re.findall(r"\]\((" + re.escape(base) + r"[^)]+)\)", read(path))
            require(links[:1] == [base + page], f"Case 01 reader link: {path}")
            if doc != "cases/01/README":
                require(len(links) == 1, f"Unexpected reader link: {path}")
                continue
            sections = []
            for link in links[1:]:
                match = re.fullmatch(re.escape(base + page) + r"#p([1-9][0-9]*)_0", link)
                require(match and int(match[1]) <= 104, f"Case 01 section: {path} {link}")
                sections.append(int(match[1]))
            if cited_sections is None:
                cited_sections = sections
            require(sections and sections == cited_sections, f"Case 01 section mismatch: {path}")


def documents():
    links = 0
    docs = [*ROOT.glob("*.md")]
    for folder in ("docs", "examples", "studies", "cases"):
        docs.extend((ROOT / folder).rglob("*.md"))
    for file in docs:
        content = read(file)
        require(content.strip() and "\ufffd" not in content, file.name)
        for ref in re.findall(r"\]\(([^)]+)\)", content):
            url = urlsplit(ref)
            if url.scheme in ("http", "https", "mailto"):
                continue
            require(not url.scheme and not url.netloc, ref)
            target = (file.parent / unquote(url.path)).resolve() if url.path else file
            require(target.is_relative_to(ROOT) and target.is_file(), f"{file.name}: {ref}")
            require(not unquote(url.path).endswith(".en.md"), f"Use the canonical English path in {file}: {ref}")
            if url.fragment:
                anchor = unquote(url.fragment)
                require(f'name="{anchor}"' in read(target) or f'id="{anchor}"' in read(target), ref)
            links += 1
    for name in ("CONTRIBUTING.md", "RESEARCH.md", "LICENSING.md", "docs/design.md",
                 "docs/ci.md", PANEL + "/REPORT.md"):
        parts = re.split(r'<a name="([^"]+)"></a>', read(name))
        require(parts[1::2] == list(LANGS) and all(s.strip() for s in parts[2::2]), name)
        language_menu(name, ["#" + lang for lang in LANGS])
    actual = {p.parent.relative_to(ROOT).as_posix() for root in ("examples", "studies")
              for p in (ROOT / root).rglob("check.py")}
    nested = {f"{SERIES}/study-{i}" for i in range(69, 76)}
    require(actual == set(GROUPS) | nested, "Check the list of public examples and studies")
    document_routes()
    reader_routes()
    indexes = {name.replace("README", "INDEX") for name in EDITIONS}
    for path in [Path("INDEX.md"), *(Path(group) / "README.md" for group in (".", *GUIDES))]:
        mirror = path.with_suffix(".en.md")
        require((ROOT / mirror).is_file() and (ROOT / mirror).read_bytes() == (ROOT / path).read_bytes(),
                f"Missing or stale English mirror: {mirror}")
        family = [path.stem + suffix + ".md" for suffix in LANGS.values()]
        for filename in family:
            language_menu(path.with_name(filename), family)
    for name in EDITIONS:
        index = name.replace("README", "INDEX")
        root_links = set(re.findall(r"\]\(([^)]+)\)", read(name)))
        index_links = set(re.findall(r"\]\(([^)]+)\)", read(index)))
        require({index, "documents.tsv"} <= root_links, f"Missing index: {name}")
        entries = {f"{group}/{name}" for group in GUIDES}
        require(indexes | entries | {name, "documents.tsv"} <= index_links, f"Incomplete index: {index}")
    for group in (".", *GUIDES):
        versions = [read(Path(group) / name) for name in EDITIONS]
        for name, text in zip(EDITIONS, versions):
            require(all(f"]({p})" in text for p in EDITIONS), f"{group}/{name}")
            if group != ".":
                require(f"]({group}/{name})" in read(name), f"Missing root link: {group}/{name}")
        tables = [[[re.findall("[0-9]+", cell) for cell in line.split("|")]
                   for line in s.splitlines() if line.startswith("|") and re.search("[0-9]", line)]
                  for s in versions]
        if group != ".":
            require(all(t == tables[0] for t in tables), f"Table mismatch: {group}")
        if group in EXAMPLES:
            digits = [sorted(re.findall("[0-9]{2,}", s)) for s in versions]
            require(all(ns == digits[0] for ns in digits), f"Multi-digit numbers differ: {group}")
        if group == SERIES or group.split("/")[-1] in INDEXED:
            numbers = [re.findall("[0-9]+", text) for text in versions]
            require(all(ns == numbers[0] for ns in numbers), f"Numbers differ: {group}")
    require('repository-code: "https://github.com/Metasociology/wom"' in read("CITATION.cff"), "citation")
    print(f"{len(docs)} documents, {links} local links, five language editions")


def metadata():
    for folder in ("tools", "examples", "studies"):
        for file in (ROOT / folder).rglob("*.py"):
            compile(read(file), file.name, "exec")
    subprocess.run(["node", "--check", "studies/04-06/receiver.mjs"], cwd=ROOT, check=True)
    documents()
    indexes()
    series_index()


def run(script, *args):
    print("Running", script, *args, flush=True)
    output = subprocess.check_output([sys.executable, "-X", "utf8", "-B", script, *args],
                                     cwd=ROOT, encoding="utf-8", timeout=240)
    require(output.strip(), f"No output: {script}")
    return output


def examples():
    first = run(EXAMPLES[0] + "/check.py")
    require("no_reply={2,3}" in first and "total=54" in first and "change_pp={+20,+40}" in first, "02")
    second = run(EXAMPLES[1] + "/check.py")
    require("A=2 B=2" in second and "0:no 1:no 2:open" in second, "03")
    require(run(PANEL + "/check.py").endswith("04 core OK\n"), "04 core")
    require(run(PANEL + "/check.py", "--full").endswith("04 full OK\n"), "04 full")
    require("separate score by metadata" in run(PANEL + "/crosscheck.py"), "04 field checks")
    require(run(PANEL + "/report.py") == read(PANEL + "/report-results.txt"), "04 saved report")
    print("Examples 02, 03 and 04, field checks and complete report match")


def studies():
    output = run(COMPARISON + "/check.py")
    require(output.endswith("04-06 OK\n") and output.count("SQL + JS / 1792") == 3, "04-06")
    for name in INDEXED:
        folder = f"studies/{name}"
        require(run(folder + "/check.py") == read(folder + "/results.json"), name)
    series()
    print("Studies 04-06, 31, 34, 49, 67-75 and rounding match (no native R or Julia run)")


def series():
    require(run(SERIES + "/check.py") == read(SERIES + "/results.json"), SERIES)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=("metadata", "examples", "studies", "all"), default="all", nargs="?")
    args = parser.parse_args()
    print("Python", sys.version.split()[0], "SQLite", sqlite3.sqlite_version, flush=True)
    for action in (metadata, examples, studies):
        if args.part in ("all", action.__name__):
            action()
