"""
Study runner: browse this repo and run its tests from a web browser.

    uv run python runner.py                 # opens http://127.0.0.1:8000
    uv run python runner.py --port 8123     # pick another port
    uv run python runner.py --no-browser    # don't open a browser tab

Works fully offline. It only uses Python's standard library, and it only
listens on your own machine (127.0.0.1), so nothing is reachable from outside.
Press Ctrl+C in the terminal to stop it.

The exercise list comes from the "Order" section of README.md, so the README
stays the single source of truth.
"""

import argparse
import ast
import builtins
import html
import io
import json
import keyword
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import tokenize
import webbrowser
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

ROOT = Path(__file__).resolve().parent
STATUS_FILE = ROOT / ".runner" / "status.json"
RUN_LOCK = threading.Lock()
TIMEOUT_ONE = 60  # seconds for one test file
TIMEOUT_ALL = 180  # seconds for the whole suite
EXERCISE_DIRS = ("structures", "algorithms", "problems")


# --------------------------------------------------------------------------
# Files and paths
# --------------------------------------------------------------------------


def safe_path(rel):
    """Resolve a path inside the project, refusing hidden folders and escapes."""
    rel = rel.strip("/")
    if not rel or any(part.startswith(".") for part in Path(rel).parts):
        return None
    path = (ROOT / rel).resolve()
    if ROOT not in path.parents:
        return None
    return path


def read_text(path):
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def rel(path):
    return path.relative_to(ROOT).as_posix()


# --------------------------------------------------------------------------
# The plan: stages and exercises, read from README.md
# --------------------------------------------------------------------------

STAGE_RE = re.compile(r"^###\s+(\d+)\.\s+(.*)$")
ITEM_RE = re.compile(
    r"^- \[[ xX]\] \[`([^`]+)`\]\(([^)]+)\) \(\[tests\]\(([^)]+)\)\):\s*(.*)$"
)


def load_plan():
    stages = []
    readme = read_text(ROOT / "README.md") or ""
    in_order = False
    for line in readme.splitlines():
        if line.startswith("## "):
            in_order = line.strip() == "## Order"
            continue
        if not in_order:
            continue
        m = STAGE_RE.match(line)
        if m:
            stages.append({"num": m.group(1), "title": m.group(2).strip(), "items": []})
            continue
        m = ITEM_RE.match(line)
        if m and stages:
            stages[-1]["items"].append(
                {"path": m.group(2), "test": m.group(3), "desc": m.group(4)}
            )
    if not stages:  # README changed shape: fall back to scanning folders
        for folder in EXERCISE_DIRS:
            items = []
            for p in sorted((ROOT / folder).glob("*.py")):
                if p.name == "__init__.py":
                    continue
                prefix = "test_problems_" if folder == "problems" else "test_"
                items.append(
                    {"path": rel(p), "test": f"tests/{prefix}{p.stem}.py", "desc": ""}
                )
            stages.append(
                {"num": str(len(stages) + 1), "title": folder, "items": items}
            )
    return stages


def all_items(stages):
    return [item for stage in stages for item in stage["items"]]


def find_item(stages, path):
    for stage in stages:
        for item in stage["items"]:
            if item["path"] == path:
                return stage, item
    return None, None


# --------------------------------------------------------------------------
# Test results
# --------------------------------------------------------------------------


def load_status():
    try:
        return json.loads(STATUS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_status(status):
    STATUS_FILE.parent.mkdir(exist_ok=True)
    STATUS_FILE.write_text(json.dumps(status, indent=1), encoding="utf-8")


def state_of(entry):
    """Turn a saved result into one word: none, timeout, error, failing, partial, done."""
    if not entry:
        return "none"
    if entry.get("timed_out"):
        return "timeout"
    if entry.get("total", 0) == 0 or (entry.get("errors") and not entry.get("passed")):
        return "error"
    if entry["passed"] == entry["total"]:
        return "done"
    return "partial" if entry["passed"] else "failing"


STATE_LABEL = {
    "none": "not run yet",
    "timeout": "timed out",
    "error": "error",
    "failing": "failing",
    "partial": "partly passing",
    "done": "passing",
}


def test_file_of(testcase):
    """tests.test_stack (or tests/test_stack.py) -> tests/test_stack.py"""
    for source in (
        testcase.get("classname", ""),
        testcase.get("name", ""),
        testcase.get("file", ""),
    ):
        source = source.replace("/", ".").removesuffix(".py")
        parts = source.split(".")
        if len(parts) >= 2 and parts[0] == "tests":
            return f"tests/{parts[1]}.py"
    return None


def parse_junit(xml_path):
    results = {}
    try:
        tree = ET.parse(xml_path)
    except (OSError, ET.ParseError):
        return results
    for case in tree.iter("testcase"):
        test_file = test_file_of(case.attrib)
        if not test_file:
            continue
        outcome, message = "passed", ""
        for tag in ("failure", "error", "skipped"):
            child = case.find(tag)
            if child is not None:
                outcome = {"failure": "failed", "error": "error", "skipped": "skipped"}[
                    tag
                ]
                message = (child.get("message") or "").strip()
                break
        entry = results.setdefault(
            test_file, {"passed": 0, "failed": 0, "errors": 0, "total": 0, "tests": []}
        )
        entry["total"] += 1
        if outcome == "passed":
            entry["passed"] += 1
        elif outcome == "failed":
            entry["failed"] += 1
        elif outcome == "error":
            entry["errors"] += 1
        entry["tests"].append(
            {
                "name": case.get("name", "?"),
                "outcome": outcome,
                "message": message[:300],
            }
        )
    return results


def as_text(data):
    if data is None:
        return ""
    return data.decode("utf-8", "replace") if isinstance(data, bytes) else data


def run_pytest(target):
    """Run pytest on one test file, or on everything when target is 'all'."""
    is_all = target == "all"
    with tempfile.TemporaryDirectory() as tmp:
        xml_path = os.path.join(tmp, "results.xml")
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            "tests" if is_all else target,
            "-q",
            "--tb=short",
            "--color=no",
            "-p",
            "no:cacheprovider",
            f"--junitxml={xml_path}",
        ]
        timed_out = False
        started = time.time()
        try:
            proc = subprocess.run(
                cmd,
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
                timeout=TIMEOUT_ALL if is_all else TIMEOUT_ONE,
            )
            output = proc.stdout + proc.stderr
        except subprocess.TimeoutExpired as exc:
            timed_out = True
            output = as_text(exc.stdout) + as_text(exc.stderr)
            output += (
                f"\n\nStopped after {exc.timeout} seconds. That usually means an "
                "infinite loop: a while loop whose condition never becomes false, "
                "or recursion that never reaches its base case."
            )
        elapsed = round(time.time() - started, 2)
        results = parse_junit(xml_path)

    output = re.sub(r"^-+ generated xml file: .*$\n?", "", output, flags=re.MULTILINE)
    if "No module named pytest" in output:
        output += "\n\npytest isn't installed in this environment. Run: uv sync"

    status = load_status()
    now = time.strftime("%Y-%m-%d %H:%M")
    for test_file, entry in results.items():
        entry["when"] = now
        status[test_file] = entry
    if not is_all and target not in results:
        status[target] = {
            "passed": 0,
            "failed": 0,
            "errors": 1,
            "total": 0,
            "tests": [],
            "timed_out": timed_out,
            "when": now,
        }
    if not is_all and timed_out:
        status[target]["timed_out"] = True
    save_status(status)

    summary = {k: 0 for k in ("passed", "failed", "errors", "total")}
    for entry in results.values():
        for k in summary:
            summary[k] += entry[k]
    file_entry = status.get(target, {})
    return {
        "output": output,
        "timed_out": timed_out,
        "seconds": elapsed,
        "summary": summary,
        "state": state_of(file_entry) if not is_all else None,
        "tests": file_entry.get("tests", []) if not is_all else [],
    }


# --------------------------------------------------------------------------
# A small Markdown renderer (enough for this repo's docs)
# --------------------------------------------------------------------------

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
CODE_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
ITALIC_RE = re.compile(r"(?<![\*\w])\*(?=\S)(.+?)(?<=\S)\*(?![\*\w])")
LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")


def slugify(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def rewrite_link(url, base_dir):
    if re.match(r"^[a-z]+:", url) or url.startswith("#"):
        return url, url.startswith(("http:", "https:"))
    target, _, anchor = url.partition("#")
    anchor = f"#{anchor}" if anchor else ""
    path = (ROOT / base_dir / target).resolve()
    if ROOT != path and ROOT not in path.parents:
        return url, False
    if path.is_dir():
        readme = path / "README.md"
        return (f"/doc/{rel(readme)}{anchor}" if readme.exists() else url), False
    r = rel(path)
    if r.endswith(".md"):
        return f"/doc/{r}{anchor}", False
    if r.split("/")[0] in EXERCISE_DIRS and r.endswith(".py"):
        return f"/ex/{r}", False
    return f"/file/{r}", False


def render_plain(text):
    text = html.escape(text, quote=False)
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    return ITALIC_RE.sub(r"<em>\1</em>", text)


def render_code_and_plain(text):
    out, pos = [], 0
    for m in CODE_RE.finditer(text):
        out.append(render_plain(text[pos : m.start()]))
        out.append(f"<code>{html.escape(m.group(1))}</code>")
        pos = m.end()
    out.append(render_plain(text[pos:]))
    return "".join(out)


def inline(text, base_dir):
    out, pos = [], 0
    for m in LINK_RE.finditer(text):
        out.append(render_code_and_plain(text[pos : m.start()]))
        href, external = rewrite_link(m.group(2), base_dir)
        extra = ' target="_blank" rel="noopener"' if external else ""
        out.append(
            f'<a href="{html.escape(href)}"{extra}>{render_code_and_plain(m.group(1))}</a>'
        )
        pos = m.end()
    out.append(render_code_and_plain(text[pos:]))
    return "".join(out)


def render_list(items, ordered, base_dir):
    tag = "ol" if ordered else "ul"
    parts = [f"<{tag}>"]
    for text in items:
        box = re.match(r"^\[([ xX])\]\s+(.*)$", text)
        if box:
            checked = " checked" if box.group(1).lower() == "x" else ""
            parts.append(
                f'<li class="task"><input type="checkbox" disabled{checked}> '
                f"{inline(box.group(2), base_dir)}</li>"
            )
        else:
            parts.append(f"<li>{inline(text, base_dir)}</li>")
    parts.append(f"</{tag}>")
    return "".join(parts)


def render_table(rows, base_dir):
    def cells(row):
        return [c.strip() for c in row.strip().strip("|").split("|")]

    head = cells(rows[0])
    body = [cells(r) for r in rows[2:]] if len(rows) > 1 else []
    out = ["<div class='table-wrap'><table><thead><tr>"]
    out += [f"<th>{inline(c, base_dir)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for row in body:
        out.append(
            "<tr>" + "".join(f"<td>{inline(c, base_dir)}</td>" for c in row) + "</tr>"
        )
    out.append("</tbody></table></div>")
    return "".join(out)


def render_markdown(md, base_dir=""):
    lines = md.split("\n")
    out, para, i = [], [], 0

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para), base_dir)}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            flush()
            lang = stripped[3:].strip()
            code, i = [], i + 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            body = "\n".join(code)
            body = highlight_python(body) if lang == "python" else html.escape(body)
            out.append(f"<pre class='code'><code>{body}</code></pre>")
            i += 1
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            flush()
            level = len(heading.group(1))
            text = inline(heading.group(2), base_dir)
            out.append(f"<h{level} id='{slugify(text)}'>{text}</h{level}>")
            i += 1
            continue
        if re.match(r"^\s*(-{3,}|\*{3,})\s*$", line):
            flush()
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i])
                i += 1
            out.append(render_table(rows, base_dir))
            continue
        if stripped.startswith(">"):
            flush()
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(
                f"<blockquote>{render_markdown(chr(10).join(quote_lines), base_dir)}</blockquote>"
            )
            continue
        item = LIST_RE.match(line)
        if item:
            flush()
            ordered = item.group(2)[0].isdigit()
            items = []
            while i < len(lines):
                cur = lines[i]
                m = LIST_RE.match(cur)
                if m and len(m.group(1)) <= 1:
                    items.append(m.group(3).strip())
                elif cur.strip() and cur.startswith((" ", "\t")) and items:
                    items[-1] += " " + cur.strip()
                elif (
                    not cur.strip()
                    and i + 1 < len(lines)
                    and LIST_RE.match(lines[i + 1])
                ):
                    pass
                else:
                    break
                i += 1
            out.append(render_list(items, ordered, base_dir))
            continue
        if not stripped:
            flush()
            i += 1
            continue
        para.append(stripped)
        i += 1
    flush()
    return "\n".join(out)


def split_sections(md, level=3):
    """Split markdown into {heading: body} at a given heading level."""
    sections, current, buf = {}, None, []
    marker = "#" * level + " "
    for line in md.splitlines():
        if line.startswith(marker):
            if current:
                sections[current] = "\n".join(buf).strip()
            current, buf = line[len(marker) :].strip(), []
        elif line.startswith("#" * (level - 1) + " ") or line.strip() == "---":
            if current:
                sections[current] = "\n".join(buf).strip()
            current, buf = None, []
        elif current:
            buf.append(line)
    if current:
        sections[current] = "\n".join(buf).strip()
    return sections


def names_defined(path):
    """Top-level function and class names in a Python file."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError):
        return set()
    return {
        node.name
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef))
    }


def matching_sections(sections, names, stem):
    """Sections whose heading names something defined in this exercise file."""
    found = []
    for heading, body in sections.items():
        tokens = [t.strip("` ") for t in re.split(r"\s*(?:/|,|\band\b)\s*", heading)]
        # Match a defined function/class name, or a capitalized topic heading
        # like "Sorting" that names the file itself.
        if any(t in names or (t[:1].isupper() and t.lower() == stem) for t in tokens):
            found.append((heading, body))
    return found


# --------------------------------------------------------------------------
# Python syntax highlighting with the tokenize module
# --------------------------------------------------------------------------

BUILTIN_NAMES = set(dir(builtins))
STRING_TYPES = {tokenize.STRING} | {
    getattr(tokenize, n)
    for n in ("FSTRING_START", "FSTRING_MIDDLE", "FSTRING_END")
    if hasattr(tokenize, n)
}


def highlight_python(src):
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(src).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return html.escape(src)
    starts = [0]
    for line in src.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))

    def offset(pos):
        row, col = pos
        return min(starts[min(row - 1, len(starts) - 1)] + col, len(src))

    out, prev, prev_name = [], 0, ""
    for tok in tokens:
        s, e = offset(tok.start), offset(tok.end)
        if s < prev:
            continue
        if s > prev:
            out.append(html.escape(src[prev:s]))
        text = src[s:e]
        cls = None
        if tok.type == tokenize.COMMENT:
            cls = "tc"
        elif tok.type in STRING_TYPES:
            cls = "ts"
        elif tok.type == tokenize.NUMBER:
            cls = "tn"
        elif tok.type == tokenize.NAME:
            if keyword.iskeyword(text) or text in ("self", "cls"):
                cls = "tk"
            elif prev_name in ("def", "class"):
                cls = "tf"
            elif text in BUILTIN_NAMES:
                cls = "tb"
            prev_name = text
        escaped = html.escape(text)
        out.append(f"<span class='{cls}'>{escaped}</span>" if cls else escaped)
        prev = e
    out.append(html.escape(src[prev:]))
    return "".join(out)


def code_block(src, language="python"):
    n = src.count("\n") + (0 if src.endswith("\n") else 1)
    gutter = "\n".join(str(i) for i in range(1, n + 1))
    body = highlight_python(src) if language == "python" else html.escape(src)
    return (
        "<div class='source'><pre class='gutter' aria-hidden='true'>"
        f"{gutter}</pre><pre class='code'><code>{body}</code></pre></div>"
    )


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------

CSS = """
:root{--bg:#f7f7f5;--panel:#fff;--text:#1d1d1b;--muted:#6b6b66;--line:#e3e2dd;
--accent:#2f5bd3;--code-bg:#f1f0ec;--done:#2e8b57;--partial:#c98a12;--fail:#c2453a;--none:#b8b7b0;
--tk:#8a3ab9;--ts:#2e7d32;--tc:#8a8a80;--tn:#b35900;--tf:#2f5bd3;--tb:#00838f}
@media (prefers-color-scheme:dark){:root{--bg:#161615;--panel:#1f1f1d;--text:#e9e8e3;--muted:#9c9b94;
--line:#33322f;--accent:#7ea2ff;--code-bg:#262624;--done:#5cc28a;--partial:#e3b341;--fail:#ef6f62;--none:#5c5b56;
--tk:#d19af5;--ts:#8fd694;--tc:#86857d;--tn:#f0a35e;--tf:#7ea2ff;--tb:#5fd3dc}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.layout{display:grid;grid-template-columns:290px 1fr;min-height:100vh}
nav{background:var(--panel);border-right:1px solid var(--line);padding:18px 14px;position:sticky;top:0;height:100vh;overflow:auto;font-size:14px}
nav .brand{font-weight:700;font-size:16px;margin:0 6px 14px;display:block;color:var(--text)}
nav h4{margin:16px 6px 4px;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
nav a{display:flex;align-items:center;gap:8px;padding:4px 6px;border-radius:6px;color:var(--text)}
nav a:hover{background:var(--code-bg);text-decoration:none}nav a.active{background:var(--code-bg);font-weight:600}
nav .stage{margin:12px 6px 2px;font-weight:600;font-size:13px}
.dot{width:9px;height:9px;border-radius:50%;flex:none;background:var(--none)}
.dot.done{background:var(--done)}.dot.partial{background:var(--partial)}
.dot.failing,.dot.error,.dot.timeout{background:var(--fail)}
main{padding:28px 40px 80px;max-width:1000px;min-width:0}
h1{font-size:26px;margin:0 0 6px}h1 code{font-size:24px;background:none;padding:0;font-weight:700}h2{margin-top:32px}h3{margin-top:24px}
.muted{color:var(--muted)}
code{background:var(--code-bg);padding:1px 5px;border-radius:4px;font:13px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace}
pre{margin:0}pre.code,pre.gutter{font:13px/20px ui-monospace,SFMono-Regular,Menlo,monospace}pre.code{background:var(--code-bg);padding:14px 16px;border-radius:8px;overflow:auto}pre code{font:inherit!important}
pre code{background:none;padding:0}
.source{display:grid;grid-template-columns:auto 1fr;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:var(--code-bg)}
.source pre.code{border-radius:0;padding-left:12px}
.gutter{padding:14px 10px;text-align:right;color:var(--muted);user-select:none;border-right:1px solid var(--line)}
.tk{color:var(--tk)}.ts{color:var(--ts)}.tc{color:var(--tc);font-style:italic}.tn{color:var(--tn)}.tf{color:var(--tf);font-weight:600}.tb{color:var(--tb)}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:16px 0}
button,.btn{font:inherit;font-size:14px;border:1px solid var(--line);background:var(--panel);color:var(--text);padding:7px 14px;border-radius:8px;cursor:pointer}
button.primary{background:var(--accent);border-color:var(--accent);color:#fff}
button:disabled{opacity:.6;cursor:wait}.btn:hover{text-decoration:none;border-color:var(--accent)}
.badge{display:inline-flex;align-items:center;gap:6px;font-size:13px;padding:3px 10px;border-radius:999px;background:var(--code-bg)}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:16px 0}
.progress{height:10px;background:var(--code-bg);border-radius:999px;overflow:hidden;margin:8px 0}
.progress div{height:100%;background:var(--done)}
.stage-card h3{margin:0 0 8px}
.item{display:flex;gap:10px;align-items:baseline;padding:5px 0;border-top:1px solid var(--line)}
.item:first-of-type{border-top:none}.item .dot{transform:translateY(1px)}
.item .desc{color:var(--muted);font-size:14px}.item .count{margin-left:auto;font-size:13px;color:var(--muted);white-space:nowrap}
ul.tests{list-style:none;padding:0;margin:8px 0}ul.tests li{padding:3px 0;font-size:14px}
ul.tests .msg{display:block;color:var(--muted);font-size:12px;margin-left:24px;white-space:pre-wrap}
.ok{color:var(--done)}.bad{color:var(--fail)}
details{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:8px 14px;margin:8px 0}
details summary{cursor:pointer;font-weight:600}
.locked{border:1px dashed var(--line);border-radius:10px;padding:16px 18px;background:var(--panel)}
.hidden{display:none}
.table-wrap{overflow:auto}table{border-collapse:collapse;margin:12px 0;font-size:14px}
th,td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}th{background:var(--code-bg)}
blockquote{border-left:3px solid var(--line);margin:12px 0;padding:2px 14px;color:var(--muted)}
li.task{list-style:none;margin-left:-20px}
.doc h1{margin-bottom:12px}
@media (max-width:820px){.layout{grid-template-columns:1fr}nav{position:static;height:auto;border-right:none;border-bottom:1px solid var(--line)}main{padding:20px 16px 60px}}
"""

JS = """
function esc(s){return s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))}
async function runTests(target, btn){
  const old = btn.textContent; btn.disabled = true; btn.textContent = 'Running...';
  const box = document.getElementById('results');
  try{
    const r = await fetch('/api/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target})});
    const d = await r.json();
    if(target === 'all'){ location.reload(); return; }
    renderResults(d);
    const dot = document.querySelector('[data-test="'+target+'"]');
    if(dot){ dot.className = 'dot ' + d.state; }
    const badge = document.getElementById('badge');
    if(badge){ badge.innerHTML = '<span class="dot '+d.state+'"></span>' + d.label; }
    if(d.state === 'done'){ unlock(); }
  }catch(e){ box.innerHTML = '<div class="card bad">Could not reach the runner. Is it still running in your terminal?</div>'; }
  btn.disabled = false; btn.textContent = old;
}
function renderResults(d){
  const s = d.summary; const box = document.getElementById('results');
  let h = '<div class="card"><strong>' + s.passed + ' / ' + s.total + ' passing</strong>';
  h += ' <span class="muted">(' + d.seconds + 's)</span>';
  if(d.timed_out) h += '<div class="bad">Timed out: probably an infinite loop.</div>';
  if(d.tests.length){
    h += '<ul class="tests">';
    for(const t of d.tests){
      const ok = t.outcome === 'passed';
      h += '<li><span class="'+(ok?'ok':'bad')+'">'+(ok?'&#10003;':'&#10007;')+'</span> <code>'+esc(t.name)+'</code>';
      if(!ok && t.message) h += '<span class="msg">'+esc(t.message)+'</span>';
      h += '</li>';
    }
    h += '</ul>';
  }
  h += '<details><summary>Full pytest output</summary><pre class="code"><code>'+esc(d.output)+'</code></pre></details></div>';
  box.innerHTML = h;
}
function unlock(){
  const l = document.getElementById('locked'); const e = document.getElementById('explanation');
  if(l) l.classList.add('hidden'); if(e) e.classList.remove('hidden');
}
"""


def page(title, body, stages, status, active=""):
    nav = ["<a class='brand' href='/'>Data Structures Revision</a>"]
    nav.append(f"<a href='/' class='{'active' if active == '/' else ''}'>Dashboard</a>")
    nav.append("<h4>Exercises</h4>")
    for stage in stages:
        nav.append(
            f"<div class='stage'>{stage['num']}. {html.escape(stage['title'])}</div>"
        )
        for item in stage["items"]:
            state = state_of(status.get(item["test"]))
            name = item["path"].split("/")[-1]
            cls = "active" if active == item["path"] else ""
            nav.append(
                f"<a class='{cls}' href='/ex/{item['path']}'>"
                f"<span class='dot {state}' data-test='{item['test']}'></span>"
                f"<span>{html.escape(item['path'].split('/')[0])}/<b>{html.escape(name)}</b></span></a>"
            )
    nav.append("<h4>Guides</h4>")
    for doc, label in [
        ("README.md", "README"),
        ("docs/big-o.md", "Big-O"),
        ("docs/python-tools.md", "Python tools"),
        ("docs/hints.md", "All hints"),
        ("docs/explanations.md", "All explanations (spoilers)"),
    ]:
        if (ROOT / doc).exists():
            cls = "active" if active == doc else ""
            nav.append(f"<a class='{cls}' href='/doc/{doc}'>{label}</a>")
    notes = sorted((ROOT / "notes").glob("*.md")) if (ROOT / "notes").exists() else []
    if notes:
        nav.append("<h4>Notes</h4>")
        for note in notes:
            r = rel(note)
            label = (
                "Index"
                if note.name == "README.md"
                else note.stem.split("-", 1)[-1].replace("-", " ").capitalize()
            )
            cls = "active" if active == r else ""
            nav.append(f"<a class='{cls}' href='/doc/{r}'>{html.escape(label)}</a>")
    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body>"
        f"<div class='layout'><nav>{''.join(nav)}</nav><main>{body}</main></div>"
        f"<script>{JS}</script></body></html>"
    )


def page_dashboard(stages, status):
    items = all_items(stages)
    done = sum(1 for it in items if state_of(status.get(it["test"])) == "done")
    tests_total = sum(status.get(it["test"], {}).get("total", 0) for it in items)
    tests_passed = sum(status.get(it["test"], {}).get("passed", 0) for it in items)
    pct = int(100 * done / len(items)) if items else 0
    ran_any = any(it["test"] in status for it in items)
    body = ["<h1>Dashboard</h1>"]
    body.append(
        f"<p class='muted'>{done} of {len(items)} exercises complete"
        + (
            f" &middot; {tests_passed} of {tests_total} tests passing (as of the last run)"
            if ran_any
            else ""
        )
        + "</p>"
    )
    body.append(f"<div class='progress'><div style='width:{pct}%'></div></div>")
    body.append(
        "<div class='toolbar'><button class='primary' onclick=\"runTests('all', this)\">"
        "Run all tests</button><span class='muted'>Checks every exercise and updates the dots.</span></div>"
        "<div id='results'></div>"
    )
    next_item = next(
        (it for it in items if state_of(status.get(it["test"])) != "done"), None
    )
    if next_item:
        body.append(
            f"<div class='card'><strong>Up next:</strong> "
            f"<a href='/ex/{next_item['path']}'><code>{html.escape(next_item['path'])}</code></a>"
            f" <span class='muted'>{html.escape(next_item['desc'])}</span></div>"
        )
    elif items:
        body.append(
            "<div class='card ok'><strong>Everything passes.</strong> Time for the stretch exercises in notes/05.</div>"
        )
    for stage in stages:
        body.append(
            f"<div class='card stage-card'><h3>{stage['num']}. {html.escape(stage['title'])}</h3>"
        )
        for it in stage["items"]:
            entry = status.get(it["test"])
            state = state_of(entry)
            count = (
                f"{entry['passed']}/{entry['total']}"
                if entry and entry.get("total")
                else STATE_LABEL[state]
            )
            body.append(
                f"<div class='item'><span class='dot {state}'></span><div>"
                f"<a href='/ex/{it['path']}'><code>{html.escape(it['path'])}</code></a>"
                f"<div class='desc'>{inline(it['desc'], '')}</div></div>"
                f"<span class='count'>{html.escape(count)}</span></div>"
            )
        body.append("</div>")
    return page("Dashboard", "".join(body), stages, status, active="/")


def page_exercise(path_str, stages, status):
    stage, item = find_item(stages, path_str)
    path = safe_path(path_str)
    if not path or not path.is_file():
        return None
    if not item:  # a .py file under an exercise folder that isn't in the README
        prefix = "test_problems_" if path_str.startswith("problems/") else "test_"
        item = {"path": path_str, "test": f"tests/{prefix}{path.stem}.py", "desc": ""}
    src = read_text(path) or ""
    entry = status.get(item["test"])
    state = state_of(entry)
    names = names_defined(path)
    stem = path.stem.lower()

    body = []
    if stage:
        body.append(
            f"<div class='muted'>Stage {stage['num']}: {html.escape(stage['title'])}</div>"
        )
    body.append(f"<h1><code>{html.escape(path_str)}</code></h1>")
    if item["desc"]:
        body.append(f"<p class='muted'>{inline(item['desc'], '')}</p>")
    vscode = "vscode://file" + quote(str(path), safe="/")
    body.append(
        "<div class='toolbar'>"
        f"<span class='badge' id='badge'><span class='dot {state}'></span>{STATE_LABEL[state]}</span>"
        f"<button class='primary' onclick=\"runTests('{item['test']}', this)\">Run tests</button>"
        f"<a class='btn' href='{vscode}'>Open in VS Code</a>"
        f"<a class='btn' href='/file/{item['test']}'>View tests</a>"
        "<span class='muted'>Edit in your editor, save, then run the tests here.</span></div>"
    )
    results = ["<div id='results'>"]
    if entry and entry.get("tests"):
        when = entry.get("when", "")
        results.append(
            f"<div class='card'><strong>{entry['passed']} / {entry['total']} passing</strong>"
            f" <span class='muted'>(last run {html.escape(when)})</span><ul class='tests'>"
        )
        for t in entry["tests"]:
            ok = t["outcome"] == "passed"
            mark = (
                "<span class='ok'>&#10003;</span>"
                if ok
                else "<span class='bad'>&#10007;</span>"
            )
            msg = (
                ""
                if ok or not t["message"]
                else f"<span class='msg'>{html.escape(t['message'])}</span>"
            )
            results.append(
                f"<li>{mark} <code>{html.escape(t['name'])}</code>{msg}</li>"
            )
        results.append("</ul></div>")
    results.append("</div>")
    body.append("".join(results))

    body.append("<h2>Code</h2>")
    body.append(code_block(src))

    hints_md = read_text(ROOT / "docs" / "hints.md") or ""
    hint_sections = matching_sections(split_sections(hints_md), names, stem)
    if hint_sections:
        body.append(
            "<h2>Hints</h2><p class='muted'>Stuck for 20 minutes? Open one hint, then go back and try again.</p>"
        )
        for heading, text in hint_sections:
            body.append(f"<h3>{inline(heading, 'docs')}</h3>")
            hints = re.findall(r"^\d+\.\s+(.*)$", text, flags=re.MULTILINE)
            for n, hint in enumerate(hints, 1):
                body.append(
                    f"<details><summary>Hint {n}</summary><p>{inline(hint, 'docs')}</p></details>"
                )

    expl_md = read_text(ROOT / "docs" / "explanations.md") or ""
    expl_sections = matching_sections(split_sections(expl_md), names, stem)
    if expl_sections:
        unlocked = state == "done"
        body.append("<h2>Explanation</h2>")
        body.append(
            f"<div id='locked' class='locked{' hidden' if unlocked else ''}'>"
            "<strong>Locked until all tests pass.</strong> Working it out yourself is the part that sticks. "
            "It unlocks automatically when your tests go green."
            "<div class='toolbar'><button onclick='unlock()'>Show anyway (spoilers)</button></div></div>"
        )
        body.append(f"<div id='explanation' class='{'' if unlocked else 'hidden'}'>")
        for heading, text in expl_sections:
            body.append(
                f"<h3>{inline(heading, 'docs')}</h3>{render_markdown(text, 'docs')}"
            )
        body.append(
            "<div class='card'><strong>Now say it out loud:</strong> explain your solution, why it's "
            "correct, and its running time, as if you were in an interview.</div></div>"
        )
    return page(path_str, "".join(body), stages, status, active=path_str)


def page_doc(path_str, stages, status):
    path = safe_path(path_str)
    if not path or not path.is_file() or path.suffix != ".md":
        return None
    md = read_text(path) or ""
    base = str(Path(path_str).parent) if "/" in path_str else ""
    title = next(
        (line[2:].strip() for line in md.splitlines() if line.startswith("# ")),
        path_str,
    )
    return page(
        title,
        f"<div class='doc'>{render_markdown(md, base)}</div>",
        stages,
        status,
        active=path_str,
    )


def page_file(path_str, stages, status):
    path = safe_path(path_str)
    if not path or not path.is_file():
        return None
    src = read_text(path)
    if src is None:
        return None
    lang = "python" if path.suffix == ".py" else "text"
    vscode = "vscode://file" + quote(str(path), safe="/")
    body = (
        f"<h1><code>{html.escape(path_str)}</code></h1>"
        f"<div class='toolbar'><a class='btn' href='{vscode}'>Open in VS Code</a></div>"
        f"{code_block(src, lang)}"
    )
    return page(path_str, body, stages, status, active=path_str)


def page_not_found(stages, status):
    return page(
        "Not found",
        "<h1>Not found</h1><p><a href='/'>Back to the dashboard</a></p>",
        stages,
        status,
    )


# --------------------------------------------------------------------------
# Server
# --------------------------------------------------------------------------


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # keep the terminal quiet
        pass

    def send(self, code, body, content_type="text/html; charset=utf-8"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        path = unquote(url.path)
        stages, status = load_plan(), load_status()
        result = None
        if path in ("/", "/index.html"):
            result = page_dashboard(stages, status)
        elif path.startswith("/ex/"):
            result = page_exercise(path[4:], stages, status)
        elif path.startswith("/doc/"):
            result = page_doc(path[5:], stages, status)
        elif path.startswith("/file/"):
            target = path[6:]
            if target.endswith(".md"):
                self.send_response(302)
                self.send_header("Location", f"/doc/{target}")
                self.end_headers()
                return
            result = page_file(target, stages, status)
        elif path == "/favicon.ico":
            self.send(204, "")
            return
        if result is None:
            self.send(404, page_not_found(stages, status))
        else:
            self.send(200, result)

    def do_POST(self):
        if urlparse(self.path).path != "/api/run":
            self.send(404, "{}", "application/json")
            return
        host = (self.headers.get("Host") or "").split(":")[0]
        origin = self.headers.get("Origin") or ""
        if host not in ("127.0.0.1", "localhost") or (
            origin
            and not re.match(r"^https?://(127\.0\.0\.1|localhost)(:\d+)?$", origin)
        ):
            self.send(403, json.dumps({"error": "forbidden"}), "application/json")
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            target = json.loads(self.rfile.read(length) or b"{}").get("target", "")
        except (ValueError, AttributeError):
            target = ""
        if target != "all":
            p = safe_path(target)
            if (
                not p
                or not p.is_file()
                or not target.startswith("tests/")
                or p.suffix != ".py"
            ):
                self.send(
                    400, json.dumps({"error": "unknown test file"}), "application/json"
                )
                return
        with RUN_LOCK:
            result = run_pytest(target)
        result["label"] = STATE_LABEL.get(result.get("state") or "none", "")
        self.send(200, json.dumps(result), "application/json")


def main():
    parser = argparse.ArgumentParser(
        description="Browse this repo and run its tests in a browser."
    )
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument(
        "--no-browser", action="store_true", help="don't open a browser tab"
    )
    args = parser.parse_args()

    server = None
    for port in range(args.port, args.port + 20):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    if server is None:
        sys.exit(f"No free port between {args.port} and {args.port + 19}.")
    url = f"http://127.0.0.1:{server.server_address[1]}"
    print(f"Study runner at {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
