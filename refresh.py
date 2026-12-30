"""Regenerate the repository landing page from the public calendar."""
import datetime as dt
import json
import os
import re
from pathlib import Path
from zoneinfo import ZoneInfo

site = Path("index.html").read_text()
schedule = json.loads(site.split('<script id="schedule" type="application/json">')[1].split('</script>')[0])
zone = ZoneInfo('America/Chicago')
now = dt.datetime.now(zone)
repo = os.environ.get("GITHUB_REPOSITORY", "HoglegsReceipts/Inwalls-Release-Index")
owner, name = repo.split('/')
home = f'https://{owner.lower()}.github.io/{name}/'
events = sorted((dt.datetime.fromisoformat(r['at'].replace('Z','+00:00')).astimezone(zone), r['title'], r['url']) for r in schedule)
next_event = next((e for e in events if e[0] > now and not e[2]), None)
lines = ['# Inwalls Research · Season One', '', 'Steven Townley · Independent research on AI behavior and digital evidence', '']
lines.extend([re.search(r'<p id="mission">(.*?)</p>', site).group(1), ''])
lines[2:2] = ["**Human-Led. AI-Assisted. Evidence-Driven.**", '']
lines.extend(['## Published · Case 001 · The Bug That Explains Itself', '', 'Grok shows a watch reply while Read Aloud describes a message mismatch. What did Copy put in Notes?', '', f'**[Read the report]({schedule[0]["url"]})** · [Watch the redacted video · 1:30]({home}cases/001/) · [Verify the files](cases/001/SHA256SUMS.txt)', ''])
if next_event:
    date,title,_ = next_event
    days = (date.date()-now.date()).days
    label = 'Today' if not days else 'Tomorrow' if days == 1 else f'{days} calendar days to go'
    lines.extend([f'## Next release · {label} · {title}', '', f'Planned for {date:%B %d, %Y at %I:%M %p %Z}. Calendar count as of {now:%b %d} Central.', ''])
else:
    lines.extend(['## Season archive', ''])
lines.extend([f'**[Open the live countdown and release index]({home})**', '', '| Central time | Investigation | Release link |','|---|---|---|'])
lines[-2:-2] = ["### Acknowledgment of AI Collaboration","","Inwalls Research openly embraces artificial intelligence as a collaborative research tool.","","AI systems have contributed to research organization, technical analysis, software development, evidence presentation, documentation, and the exploration of alternative explanations.","","Their contributions are intentionally acknowledged. The same technology being evaluated throughout this research has also helped make portions of this work possible.","","All research conclusions, publication decisions, and responsibility for the accuracy of published findings remain with the human researcher.","","We believe that transparency about AI-assisted research strengthens accountability, encourages reproducibility, and demonstrates the constructive potential of human–AI collaboration.","","**Principal Researcher:** Steven Townley  ","**AI Research Assistance:** ChatGPT by OpenAI, with additional systems credited where applicable.",""]
for date,title,url in events:
    case_link = bool(re.fullmatch(r"https://github[.]com/HoglegsReceipts/Inwalls-Release-Index/tree/main/cases/[0-9]{3}", url))
    if url and not case_link and not re.fullmatch(r'https://github.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/?',url):
        raise ValueError('Use a GitHub repository link')
    status = f'[Read case]({url})' if case_link else f'[View repository]({url})' if url else 'Link pending' if date<=now else 'Planned'
    label_date = date.strftime('%b %d, %Y' if url else '%b %d · %H:%M %Z')
    lines.append(f'| {label_date} | {title} | {status} |')
lines.extend(['','[Research toolkit](https://github.com/HoglegsReceipts/AI-Research-Toolkit) · [Welcome kit](https://github.com/HoglegsReceipts/AI-Newcomer-Welcome-Kit)', ''])
# The live index is the single source for both notices.
notice = site.split('<aside id="publication"', 1)[1].split('</aside>', 1)[0]
title = re.search(r'<h2[^>]*>(.*?)</h2>', notice).group(1)
paragraphs = re.findall(r'<p>(.*?)</p>', notice.split('<details>')[0], re.S)
links = re.findall(r'<a href="(https://docs.github.com/[^"]+)">([^<]+)</a>', notice)
if len(paragraphs) < 4 or len(links) < 9:
    raise ValueError("Incomplete publication notice. Check the policy links and paragraphs.")
lines.extend(['## ' + title, ''])
for paragraph in paragraphs:
    lines.extend([paragraph, ''])
lines.extend(['**[How we apply GitHub’s rules](PUBLICATION-POLICY.md)** · [Release review record](cases/001/REVIEW.md)', '', '### Official GitHub sources', ''])
lines.extend([' · '.join(f'[{name}]({url})' for url, name in links), '', '[Report a concern](SECURITY.md)', ''])
lines.extend(["---","","> “Some of the tools that helped us discover the limitations of artificial intelligence also helped us discover the extent of our own potential.”",">","> — Inwalls Research",""])
Path('README.md').write_text('\n'.join(lines))
