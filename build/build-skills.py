# -*- coding: utf-8 -*-
"""Day 2 L2.5 sample skills: three ready-made skills trainees download, read and try.

Each ZIP has the skill folder at its root with a SKILL.md inside (the format claude.ai expects at
Customize > Skills). Descriptions stay under 200 characters, the claude.ai limit.
Writes site/alshaya-skill-<name>.zip.
"""
import pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

from skills_data import SKILLS, skill_md

for name, (desc, body) in SKILLS.items():
    assert len(desc) <= 200, (name, len(desc))
    out = SITE / f"alshaya-skill-{name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        info = zipfile.ZipInfo(f"{name}/SKILL.md", date_time=(2026, 12, 1, 0, 0, 0))
        z.writestr(info, skill_md(name))
    print("wrote", out.name, out.stat().st_size, "bytes")
