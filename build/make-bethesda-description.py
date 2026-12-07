#!/usr/bin/env python3
"""Make docs/bethesda-description.txt (the Full Description for the Bethesda.net page) from docs/release-notes-1.0.md: plain text, without the Nexus install steps, credits and AI sections,
with a PlayStation note on top. Rerun after the notes change:  python3 build/make-bethesda-description.py"""
import re
from pathlib import Path
root = Path(__file__).resolve().parent.parent
src = (root / 'docs/release-notes-1.0.md').read_text(encoding='utf-8')
parts = re.split(r'^## ', src, flags=re.M)
secs = {p.split('\n', 1)[0].strip(): p.split('\n', 1)[1] for p in parts[1:]}
plain = lambda t: re.sub(r'\n{3,}', '\n\n', t.replace('**', '').replace('`', '').replace('*', '').strip())
out = ["INITIAL PLAYSTATION RELEASE: I build and test on a PC (Steam Deck) and could not test on PlayStation before uploading. Please tell me what you see.", ""]
for k in ['What it is', 'What you need', 'Getting started', 'What the pieces do', 'Known issues', 'Please tell me what you think', 'Permissions and credits']:
    body = plain(secs[k])
    if k == 'What you need':
        body = re.sub(r"\s*\(the plugin.s masters are[^)]*\)", '', body).replace(' No script extender.', '')
        body = body.replace('- No scripts and no other mods. A light plugin (ESL-flagged); it adds no Papyrus.', '- No scripts and no other mods needed.')
    out += [k.upper(), body, '']
txt = '\n'.join(out).strip() + '\n'
txt = txt.replace('THIS MATERIAL IS NOT MADE, GUARANTEED OR SUPPORTED BY ZENIMAX OR ITS AFFILIATES.', '').replace(' DLC .', ' DLC.').rstrip() + '\n'
(root / 'docs/bethesda-description.txt').write_text(txt, encoding='utf-8')
print(len(txt), 'characters')
