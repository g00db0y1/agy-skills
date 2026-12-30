#!/usr/bin/env python3
"""Cross-platform, read-only repository mapper for the `study` skill.

Produces a compact, high-signal overview of a repository for technical study:
  - Manifests, framework/infra configs, and existing docs (plus .rederive/ signals)
  - Git history highlights (recent, earliest, turning-point, and largest commits)
  - Static code structure (entry points, shared core, orchestrators, import graph,
    and most-used external dependencies) across JS/TS, Python, Go, and Rust

Strictly read-only: never modifies files, never executes repository code, and never
prints `.rederive/map.md` contents so active Socratic sessions are never spoiled.

Usage:
    python3 -I scripts/repo_map.py [repo_path]
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Directories skipped during filesystem walk
IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".rederive",
    ".next",
    ".nuxt",
    ".svelte-kit",
    ".turbo",
    ".cache",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    "bower_components",
    "vendor",
    "third_party",
    "dist",
    "build",
    "out",
    "target",
    "coverage",
    ".vercel",
    ".output",
    ".idea",
    ".vscode",
}

NOISE_FILE_RE = re.compile(
    r"(^|/)(node_modules|vendor|dist|build|\.next|\.nuxt|target|third_party|coverage|__pycache__)/|"
    r"(package-lock\.json|yarn\.lock|pnpm-lock\.yaml|bun\.lockb?|Cargo\.lock|poetry\.lock|"
    r"uv\.lock|Pipfile\.lock|go\.sum|Gemfile\.lock|composer\.lock|"
    r"\.min\.(js|css)|\.map|\.snap|\.svg|\.png|\.jpe?g|\.gif|\.webp|\.ico|\.woff2?|\.ttf|\.pdf)$",
    re.IGNORECASE,
)

TEST_PATH_RE = re.compile(
    r"(^|/)(tests?|__tests__|spec|e2e|fixtures?)/|(^|/)test_|[._](test|spec)\.[a-z0-9]+$",
    re.IGNORECASE,
)

MANIFEST_EXACT = {
    "package.json",
    "tsconfig.json",
    "pyproject.toml",
    "requirements.txt",
    "setup.py",
    "setup.cfg",
    "Pipfile",
    "go.mod",
    "Cargo.toml",
    "Gemfile",
    "composer.json",
    "pom.xml",
    "Makefile",
    "Dockerfile",
    "vercel.json",
    "netlify.toml",
    "fly.toml",
    "render.yaml",
    "railway.json",
    "Procfile",
    ".env.example",
    ".env.sample",
    "schema.prisma",
    "supabase/config.toml",
}

MANIFEST_RE = re.compile(
    r"(^|/)("
    r"next\.config\.[^/]+|vite\.config\.[^/]+|nuxt\.config\.[^/]+|"
    r"svelte\.config\.[^/]+|astro\.config\.[^/]+|remix\.config\.[^/]+|"
    r"tailwind\.config\.[^/]+|drizzle\.config\.[^/]+|prisma/schema\.prisma|"
    r"docker-compose[^/]*\.ya?ml|Dockerfile(\.[^/]+)?|"
    r"requirements[^/]*\.txt|build\.gradle(\.kts)?|"
    r"\.github/workflows/[^/]+\.ya?ml|alembic\.ini|wrangler\.toml"
    r")$",
    re.IGNORECASE,
)

DOC_RE = re.compile(
    r"(^|/)("
    r"readme[^/]*|architecture[^/]*|design[^/]*|adr[^/]*|rfc[^/]*|"
    r"decisions?[^/]*|internals[^/]*|contributing[^/]*|security[^/]*"
    r")(\.(md|mdx|txt|rst))?$",
    re.IGNORECASE,
)

TURNING_POINT_RE = re.compile(
    r"introduc|refactor|rewrit|replac|migrat|switch(ed)? (to|from)|redesign|"
    r"architect|instead of|move (to|from)|extract|split|remove|drop|deprecat|"
    r"perf|cache|async|concurren|schema|protocol|auth|billing|queue|worker|v[0-9]+\.0",
    re.IGNORECASE,
)

JS_EXT = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"}
PY_EXT = {".py"}
GO_EXT = {".go"}
RS_EXT = {".rs"}
SOURCE_EXT = JS_EXT | PY_EXT | GO_EXT | RS_EXT | {".java", ".kt", ".rb", ".php", ".cs", ".c", ".h", ".cpp", ".hpp", ".swift"}

ENTRY_NAME_RE = re.compile(
    r"(^|/)(index|main|app|server|cli|__main__|mod|lib|page|layout|route)\.[a-z0-9]+$",
    re.IGNORECASE,
)

# Import patterns
JS_IMPORT_RE = re.compile(
    r"""(?:import\s+(?:[^'"]*?\s+from\s+)?|export\s+[^'"]*?\s+from\s+|require\s*\(\s*|import\s*\(\s*)['"]([^'"]+)['"]"""
)
PY_FROM_RE = re.compile(r"^\s*from\s+(\.+[\w.]*|[\w.]+)\s+import\s+([^\n#]+)", re.MULTILINE)
PY_IMPORT_RE = re.compile(r"^\s*import\s+([^\n#]+)", re.MULTILINE)
GO_IMPORT_ONE_RE = re.compile(r'^\s*import\s+(?:[\w._]+\s+)?"([^"]+)"', re.MULTILINE)
GO_IMPORT_BLOCK_RE = re.compile(r"import\s*\((.*?)\)", re.DOTALL)
RS_MOD_RE = re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?mod\s+(\w+)\s*([;{])", re.MULTILINE)
RS_USE_RE = re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?use\s+([^;]+);", re.MULTILINE)

MAX_FILE_BYTES = 256 * 1024


def posix(path: str | Path) -> str:
    return Path(path).as_posix().lstrip("./")


def read_text_safe(full_path: Path, limit: int = MAX_FILE_BYTES) -> str:
    try:
        with full_path.open("rb") as f:
            raw = f.read(limit)
        if b"\x00" in raw[:4096]:
            return ""
        return raw.decode("utf-8", errors="replace")
    except OSError:
        return ""


def run_git(repo: Path, args: list[str], timeout: int = 15) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""


def collect_files(repo: Path) -> list[str]:
    """Return sorted repo-relative POSIX file paths, respecting git ls-files when available."""
    rc, out = run_git(repo, ["ls-files", "--cached", "--others", "--exclude-standard"])
    if rc == 0 and out.strip():
        results = []
        for line in out.splitlines():
            rel = line.strip().replace("\\", "/")
            if not rel:
                continue
            parts = rel.split("/")
            if any(p in IGNORE_DIRS for p in parts[:-1]):
                continue
            full = repo / rel
            if full.is_file() and not full.is_symlink():
                results.append(rel)
        return sorted(set(results))

    results = []
    for root, dirs, filenames in os.walk(repo, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS)
        rel_root = Path(root).relative_to(repo)
        for name in sorted(filenames):
            full = Path(root) / name
            if full.is_symlink() or not full.is_file():
                continue
            rel = posix(rel_root / name) if str(rel_root) != "." else name
            results.append(rel)
    return results


def print_git_history(repo: Path) -> None:
    rc, is_wt = run_git(repo, ["rev-parse", "--is-inside-work-tree"])
    if rc != 0 or is_wt.strip() != "true":
        print("## Git History")
        print("NOT_A_GIT_REPO: No git history available; rely on manifests, docs, and code structure below.")
        return

    _, total = run_git(repo, ["rev-list", "--count", "HEAD"])
    _, first = run_git(repo, ["log", "--reverse", "--format=%ad", "--date=short"])
    _, last = run_git(repo, ["log", "-1", "--format=%ad", "--date=short"])
    _, head_sha = run_git(repo, ["rev-parse", "--short", "HEAD"])
    _, shallow = run_git(repo, ["rev-parse", "--is-shallow-repository"])
    _, shortlog = run_git(repo, ["shortlog", "-sn", "HEAD"])

    first_date = first.splitlines()[0].strip() if first.strip() else "unknown"
    last_date = last.strip() or "unknown"
    authors = len([ln for ln in shortlog.splitlines() if ln.strip()])

    print("## Git History")
    print(
        f"commits: {total.strip() or '0'} | first: {first_date} | last: {last_date} "
        f"| authors: {authors} | HEAD: {head_sha.strip() or 'none'}"
    )
    if shallow.strip() == "true":
        print("NOTE: Shallow clone detected; early commit history may be truncated.")

    _, recent = run_git(repo, ["log", "-n", "10", "--format=%h %ad %s", "--date=short"])
    if recent.strip():
        print("\n### Recent commits (latest 10)")
        print(recent.strip())

    _, earliest = run_git(repo, ["log", "--reverse", "--format=%h %ad %s", "--date=short"])
    earliest_lines = [ln for ln in earliest.splitlines() if ln.strip()][:8]
    if earliest_lines and int(total.strip() or "0") > 10:
        print("\n### Earliest commits (origin story)")
        print("\n".join(earliest_lines))

    # Single git log pass for turning-point commits, largest commits, and most-changed files
    rc, log_out = run_git(
        repo,
        ["log", "--no-merges", "-n", "500", "--format=@%h\t%ad\t%s", "--date=short", "--name-only"],
        timeout=20,
    )
    if rc != 0 or not log_out.strip():
        return

    turning_points: list[str] = []
    commit_sizes: list[tuple[int, str]] = []
    file_churn: Counter[str] = Counter()

    cur_header = ""
    cur_count = 0

    def flush() -> None:
        if cur_header and cur_count > 0:
            commit_sizes.append((cur_count, cur_header))

    for line in log_out.splitlines():
        if line.startswith("@"):
            flush()
            parts = line[1:].split("\t", 2)
            sha = parts[0] if len(parts) > 0 else ""
            date = parts[1] if len(parts) > 1 else ""
            subj = parts[2] if len(parts) > 2 else ""
            cur_header = f"{sha} {date} {subj}"
            cur_count = 0
            if len(turning_points) < 25 and TURNING_POINT_RE.search(subj):
                turning_points.append(cur_header)
        elif line.strip():
            path = line.strip().replace("\\", "/")
            if NOISE_FILE_RE.search(path):
                continue
            file_churn[path] += 1
            if not TEST_PATH_RE.search(path):
                cur_count += 1
    flush()

    if turning_points:
        print("\n### Turning-point commits (by message keywords; verify against diffs)")
        for item in turning_points:
            print(item)

    if commit_sizes:
        print("\n### Largest commits by non-test files touched (top 10)")
        for count, header in sorted(commit_sizes, key=lambda x: (-x[0], x[1]))[:10]:
            print(f"{count:3d} files  {header}")

    if file_churn:
        print("\n### Most frequently changed files (top 15)")
        for path, count in file_churn.most_common(15):
            print(f"{count:3d}x  {path}")


def resolve_js(src: str, spec: str, fileset: set[str]) -> str | None:
    if not spec.startswith("."):
        # Handle common path aliases like @/ or ~/ pointing to src/ or repo root
        if spec.startswith("@/") or spec.startswith("~/"):
            tail = spec[2:]
            for prefix in ("src/", ""):
                cand = posix(prefix + tail)
                hit = _match_js_candidate(cand, fileset)
                if hit:
                    return hit
        return None
    base_dir = os.path.dirname(src)
    cand = posix(os.path.normpath(os.path.join(base_dir, spec)))
    return _match_js_candidate(cand, fileset)


def _match_js_candidate(cand: str, fileset: set[str]) -> str | None:
    if cand in fileset:
        return cand
    # TypeScript ESM imports often write .js for .ts source files
    stem, ext = os.path.splitext(cand)
    if ext in {".js", ".mjs", ".cjs"}:
        for alt in (".ts", ".tsx", ".mts", ".cts", ".jsx"):
            if stem + alt in fileset:
                return stem + alt
    for ext_try in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"):
        if cand + ext_try in fileset:
            return cand + ext_try
    for idx in ("index.ts", "index.tsx", "index.js", "index.jsx"):
        joined = f"{cand}/{idx}" if cand else idx
        if joined in fileset:
            return joined
    return None


def resolve_py(src: str, module: str, fileset: set[str]) -> str | None:
    if module.startswith("."):
        dots = len(module) - len(module.lstrip("."))
        rest = module.lstrip(".")
        cur = os.path.dirname(src)
        for _ in range(dots - 1):
            cur = os.path.dirname(cur)
        rel = os.path.join(cur, *rest.split(".")) if rest else cur
        rel = posix(os.path.normpath(rel))
        for cand in (f"{rel}.py", f"{rel}/__init__.py"):
            if cand in fileset:
                return cand
        return None
    rel = module.replace(".", "/")
    for prefix in ("", "src/"):
        for cand in (f"{prefix}{rel}.py", f"{prefix}{rel}/__init__.py"):
            if cand in fileset:
                return cand
    return None


def analyze_structure(repo: Path, files: list[str]) -> None:
    fileset = set(files)
    sources = [f for f in files if os.path.splitext(f)[1].lower() in SOURCE_EXT and not NOISE_FILE_RE.search(f)]
    non_test_sources = [f for f in sources if not TEST_PATH_RE.search(f)]

    print("## Codebase Size & Languages")
    test_count = len(sources) - len(non_test_sources)
    print(f"total tracked/visible files: {len(files)} | source files: {len(sources)} ({test_count} tests)")
    ext_counts = Counter(os.path.splitext(f)[1].lower() for f in non_test_sources)
    if ext_counts:
        print("by extension: " + ", ".join(f"{ext} ({n})" for ext, n in ext_counts.most_common(8)))

    # Top-level layout
    top_counts: Counter[str] = Counter()
    for f in files:
        if NOISE_FILE_RE.search(f):
            continue
        parts = f.split("/")
        top_counts[parts[0] + "/" if len(parts) > 1 else parts[0]] += 1
    print("\n## Top-Level Layout")
    for name, count in top_counts.most_common(20):
        print(f"{count:4d}  {name}")

    # Manifests & configs
    manifests = [
        f for f in files
        if os.path.basename(f) in MANIFEST_EXACT or MANIFEST_RE.search(f)
    ]
    print("\n## Manifests, Framework & Infra Configs")
    if manifests:
        for m in manifests[:30]:
            print(f"- {m}")
    else:
        print("(none detected)")

    # Docs & study/rederive signals
    docs = [f for f in files if DOC_RE.search(f) or f.startswith("docs/")]
    study_docs = [f for f in files if f.startswith("docs/study/")]
    rederive_dir = repo / ".rederive"
    has_rederive_log = (rederive_dir / "log.md").is_file()
    has_rederive_map = (rederive_dir / "map.md").is_file()

    print("\n## Documentation & Companion Signals")
    if docs:
        for d in docs[:25]:
            print(f"- {d}")
    else:
        print("- (no README or docs/ files detected)")
    if study_docs:
        print(f"- Existing study docs detected: {len(study_docs)} file(s) under docs/study/")
    if has_rederive_log:
        print("- Companion signal: .rederive/log.md exists (read this to prioritize weak spots & better ideas)")
    if has_rederive_map:
        print("- Companion signal: .rederive/map.md exists (DO NOT read or reveal unless user confirms they finished rederive)")

    # Go module name if present
    go_module = ""
    if "go.mod" in fileset:
        m = re.search(r"^\s*module\s+(\S+)", read_text_safe(repo / "go.mod"), re.MULTILINE)
        if m:
            go_module = m.group(1)

    edges: dict[str, set[str]] = defaultdict(set)
    external: Counter[str] = Counter()
    line_counts: dict[str, int] = {}

    go_by_dir: dict[str, list[str]] = defaultdict(list)
    for f in non_test_sources:
        if f.endswith(".go"):
            go_by_dir[os.path.dirname(f)].append(f)

    node_builtins = {
        "assert", "buffer", "child_process", "cluster", "console", "crypto", "dgram",
        "dns", "events", "fs", "http", "http2", "https", "module", "net", "os", "path",
        "perf_hooks", "process", "querystring", "readline", "stream", "string_decoder",
        "timers", "tls", "tty", "url", "util", "v8", "vm", "worker_threads", "zlib",
    }
    py_stdlib = set(getattr(sys, "stdlib_module_names", ())) | {"__future__"}

    for src in non_test_sources:
        text = read_text_safe(repo / src)
        line_counts[src] = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
        ext = os.path.splitext(src)[1].lower()

        if ext in JS_EXT:
            for spec in JS_IMPORT_RE.findall(text):
                target = resolve_js(src, spec, fileset)
                if target and target != src:
                    edges[src].add(target)
                elif not spec.startswith((".", "@/", "~/", "node:")):
                    parts = spec.split("/")
                    pkg = "/".join(parts[:2]) if spec.startswith("@") else parts[0]
                    if pkg and pkg not in node_builtins:
                        external[pkg] += 1

        elif ext in PY_EXT:
            for mod, _names in PY_FROM_RE.findall(text):
                target = resolve_py(src, mod, fileset)
                if target and target != src:
                    edges[src].add(target)
                elif not mod.startswith("."):
                    root_mod = mod.split(".")[0]
                    if root_mod and root_mod not in py_stdlib:
                        external[root_mod] += 1
            for group in PY_IMPORT_RE.findall(text):
                for item in group.split(","):
                    mod = item.strip().split(" ")[0]
                    if not mod:
                        continue
                    target = resolve_py(src, mod, fileset)
                    if target and target != src:
                        edges[src].add(target)
                    else:
                        root_mod = mod.split(".")[0]
                        if root_mod and root_mod not in py_stdlib:
                            external[root_mod] += 1

        elif ext in GO_EXT:
            specs = GO_IMPORT_ONE_RE.findall(text)
            for block in GO_IMPORT_BLOCK_RE.findall(text):
                specs.extend(re.findall(r'"([^"]+)"', block))
            for spec in specs:
                if go_module and (spec == go_module or spec.startswith(go_module + "/")):
                    sub = "" if spec == go_module else spec[len(go_module) + 1 :]
                    for target in go_by_dir.get(sub, ()):
                        if target != src:
                            edges[src].add(target)
                elif "." in spec.split("/")[0]:
                    external[spec] += 1

        elif ext in RS_EXT:
            src_dir = os.path.dirname(src)
            for mod_name, sep in RS_MOD_RE.findall(text):
                if sep != ";":
                    continue
                for cand in (
                    posix(os.path.join(src_dir, f"{mod_name}.rs")),
                    posix(os.path.join(src_dir, mod_name, "mod.rs")),
                ):
                    if cand in fileset and cand != src:
                        edges[src].add(cand)
                        break
            for use_expr in RS_USE_RE.findall(text):
                root_seg = use_expr.strip().split("::")[0].strip()
                if root_seg and root_seg not in {"crate", "self", "super", "std", "core", "alloc"}:
                    external[root_seg] += 1

    indegree = Counter(t for targets in edges.values() for t in targets)

    # Entry points
    print("\n## Entry Points")
    entries: list[str] = []
    if "package.json" in fileset:
        try:
            pkg = json.loads(read_text_safe(repo / "package.json"))
            for key in ("main", "module", "bin"):
                val = pkg.get(key)
                if isinstance(val, str):
                    entries.append(f"package.json {key}: {val}")
                elif isinstance(val, dict):
                    for k, v in list(val.items())[:5]:
                        entries.append(f"package.json bin {k}: {v}")
            scripts = pkg.get("scripts", {})
            if isinstance(scripts, dict):
                for k in ("dev", "start", "build", "test"):
                    if k in scripts:
                        entries.append(f"package.json script {k}: {str(scripts[k])[:90]}")
        except (ValueError, TypeError):
            pass

    for src in non_test_sources:
        if src.count("/") <= 4 and (
            ENTRY_NAME_RE.search(src)
            or (src.endswith(".py") and 'if __name__ == "__main__"' in read_text_safe(repo / src)[-2500:])
        ):
            entries.append(f"{src} ({line_counts.get(src, 0)} lines, imported by {indegree[src]})")

    if entries:
        for e in entries[:20]:
            print(f"- {e}")
    else:
        print("- (none matched by convention; start from the top orchestrators below)")

    if indegree:
        print("\n## Most Imported Internal Files (Shared Core, top 15)")
        for path, n in sorted(indegree.items(), key=lambda kv: (-kv[1], kv[0]))[:15]:
            print(f"{n:3d}  {path} ({line_counts.get(path, 0)} lines)")

    out_ranked = sorted(((len(t), src) for src, t in edges.items() if t), key=lambda kv: (-kv[0], kv[1]))
    if out_ranked:
        print("\n## Files Importing the Most Internal Files (Orchestrators, top 10)")
        for n, path in out_ranked[:10]:
            print(f"{n:3d}  {path} ({line_counts.get(path, 0)} lines)")

    if line_counts:
        print("\n## Largest Non-Test Source Files (top 10)")
        for path, n in sorted(line_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:10]:
            print(f"{n:5d} lines  {path}")

    central = {p for p, _ in indegree.most_common(10)} | {p for _, p in out_ranked[:6]}
    if central:
        edge_lines = []
        for src in sorted(central):
            targets = sorted(t for t in edges.get(src, ()) if t in central)
            if targets:
                edge_lines.append(f"{src} -> {', '.join(targets)}")
        if edge_lines:
            print("\n## Key Dependency Edges Among Central Files")
            for ln in edge_lines[:25]:
                print(ln)

    if external:
        print("\n## Most Referenced External Packages (top 15)")
        print(", ".join(f"{pkg} ({n})" for pkg, n in external.most_common(15)))


def main() -> int:
    target = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    if not target.exists() or not target.is_dir():
        print(f"ERROR: Target path is not an existing directory: {target}", file=sys.stderr)
        return 1

    print(f"# Repository Study Map: {target.name}")
    print(f"path: {target}")
    print()

    files = collect_files(target)
    analyze_structure(target, files)
    print()
    print_git_history(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
