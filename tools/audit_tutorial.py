"""Audit a single tutorial .qmd against making-tutorials guide & style rules.

Usage: python3 tools/audit_tutorial.py <tutorial_dir> <chapter_txt>
"""
import os
import re
import subprocess
import sys

tut_dir = sys.argv[1].rstrip("/")
chap_txt = sys.argv[2]
slug = os.path.basename(tut_dir)
qmd_path = os.path.join(tut_dir, f"{slug}.qmd")

errors = []
if not os.path.exists(qmd_path):
    print(f"FAIL: missing {qmd_path}")
    sys.exit(1)

raw = open(qmd_path, encoding="utf-8").read()
lines = raw.splitlines()

# 1. Overlap check
res = subprocess.run(
    ["python3", "/workspaces/efron.inference/tools/overlap.py", qmd_path, chap_txt],
    capture_output=True, text=True
)
if res.returncode != 0:
    errors.append(f"overlap.py failed:\n{res.stdout.strip()}")

# 2. Strip YAML and fenced blocks for prose checks
in_fence = None
prose_lines = []
fences_blocks = []
cur_block = []
cur_info = ""
cur_start = 0

yaml_end = 0
if lines and lines[0].strip() == "---":
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            yaml_end = idx
            break

yaml_text = "\n".join(lines[1:yaml_end])
m_ord = re.search(r"ordering:\s*(\d+)", yaml_text)
ordering = int(m_ord.group(1)) if m_ord else 0

for idx in range(yaml_end + 1, len(lines)):
    ln = lines[idx]
    if in_fence is None:
        m = re.match(r"^(`{3,})(.*)$", ln)
        if m:
            in_fence = m.group(1)
            cur_info = m.group(2).strip()
            cur_start = idx + 1
            cur_block = []
        else:
            prose_lines.append((idx + 1, ln))
    else:
        if re.match(r"^" + re.escape(in_fence) + r"\s*$", ln):
            fences_blocks.append((cur_start, cur_info, cur_block))
            in_fence = None
        else:
            cur_block.append(ln)

# Check semicolons and accidental knitr inline `r ...` in prose (ignore HTML entities like &nbsp; and URLs)
for lno, ln in prose_lines:
    if re.search(r"`r\s+[^`]+`", ln):
        errors.append(f"Line {lno}: accidental knitr inline `r ...` code in prose: {ln}")
    cleaned = re.sub(r"`[^`]+`", "", ln)
    cleaned = re.sub(r"https?://\S+", "", cleaned)
    cleaned = re.sub(r"&[a-zA-Z0-9#]+;", "", cleaned)
    if ";" in cleaned:
        errors.append(f"Line {lno}: semicolon in prose: {ln}")

# Check pipes and forbidden options
if "%>%" in raw:
    errors.append("Uses %>% instead of native |>")
if re.search(r"cache:\s*true|analysis_cache", raw):
    errors.append("Uses caching (forbidden in efron.inference)")
if re.search(r"^#\|\s*fig-(width|height):", raw, flags=re.M):
    errors.append("Uses hidden #| fig-width or fig-height")

# Check exercise count & numbering
ex_headers = [ln for _, ln in prose_lines if ln.startswith("### Exercise ")]
if not (25 <= len(ex_headers) <= 35):
    errors.append(f"Exercise count is {len(ex_headers)}, expected 25..35")

# Section-by-section exercise numbering & chunk label sequential check
sec_slug = None
ex_num = 0
for idx in range(yaml_end + 1, len(lines)):
    ln = lines[idx]
    m_sec = re.match(r"^##\s+(.+)$", ln)
    if m_sec and not ln.startswith("###"):
        title = m_sec.group(1).strip()
        sec_slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        ex_num = 0
    m_ex = re.match(r"^### Exercise (\d+)\s*$", ln)
    if m_ex:
        got = int(m_ex.group(1))
        ex_num += 1
        if got != ex_num:
            errors.append(f"Line {idx+1}: expected '### Exercise {ex_num}' in ## {sec_slug}, got {got}")

# Check plot chunks have #| fig-alt:
for start, info, blk in fences_blocks:
    if info == "{r}":
        body = "\n".join(blk)
        if ("ggplot(" in body or "plot(" in body) and "#| fig-alt:" not in body:
            errors.append(f"Chunk at line {start} draws a plot but lacks #| fig-alt:")

# Voice & Chrome/Edge & help-page checks
voice_cnt = len(re.findall(r"allow_audio\s*=\s*TRUE", raw))
if voice_cnt < 3:
    errors.append(f"Only {voice_cnt} voice questions (expected >= 3)")
if "Chrome" not in raw or "Edge" not in raw:
    errors.append("Missing Chrome or Edge browser note in Introduction")

help_cnt = len(re.findall(r"run \?[A-Za-z]", raw))
exp_help = 1 if ordering in (1, 2) else 0
if help_cnt != exp_help:
    errors.append(f"Help-page exercise count is {help_cnt}, expected {exp_help} for chapter {ordering}")

if "https://hastie.su.domains/CASI/" not in raw:
    errors.append("Missing book link https://hastie.su.domains/CASI/")

# Run learnr2::check_tutorial statically
r_cmd = (
    f'p <- learnr2::check_tutorial("{tut_dir}", error = FALSE); '
    'if (nrow(p) > 0) { apply(p, 1, function(r) cat(r["severity"], ":", r["check"], "-", r["message"], "\\n")); quit(status = 1) }'
)
res_r = subprocess.run(["Rscript", "-e", r_cmd], capture_output=True, text=True)
if res_r.returncode != 0:
    errors.append(f"learnr2::check_tutorial issues:\n{res_r.stdout.strip()}\n{res_r.stderr.strip()}")

if errors:
    print(f"AUDIT FAILED for {slug}:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
else:
    print(f"AUDIT PASSED for {slug}: {len(ex_headers)} exercises, {voice_cnt} voice questions, 0 overlap, 0 warnings.")
