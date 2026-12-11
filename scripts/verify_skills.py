"""SKILL.md frontmatter 校验：符合 agent skill 平台的硬性约束。"""
import re
import io
import os
import sys

# 从脚本自身位置定位仓库根（脚本在 scripts/ 下），任意 cwd 均可执行
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FILES = [
    "skills/group-chat-digest/SKILL.md",
    "skills/ima-inbox/SKILL.md",
    "skills/feishu-bitable-tasks/SKILL.md",
    "skills/one-click-builder/SKILL.md",
]

ok = True
for f in FILES:
    path = os.path.join(REPO_ROOT, f)
    if not os.path.exists(path):
        print("FAIL %s: file not found" % f)
        ok = False
        continue
    t = io.open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", t, re.S)
    if not m:
        print("FAIL %s: no frontmatter" % f)
        ok = False
        continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name:
        print("FAIL %s: no name field" % f)
        ok = False
        continue
    if not desc:
        print("FAIL %s: no description field" % f)
        ok = False
        continue
    n = name.group(1).strip().strip('"')
    d = desc.group(1).strip()
    problems = []
    if len(n) > 64:
        problems.append("name too long (%d>64)" % len(n))
    if not re.match(r"^[a-z0-9-]+$", n):
        problems.append("name has invalid chars: %r" % n)
    if len(d) > 1024:
        problems.append("description too long (%d>1024)" % len(d))
    if problems:
        print("FAIL %s: %s" % (f, "; ".join(problems)))
        ok = False
    else:
        print("OK   %s: name=%s name_len=%d desc_len=%d" % (f, n, len(n), len(d)))

sys.exit(0 if ok else 1)
