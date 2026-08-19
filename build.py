#!/usr/bin/env python3
"""Собирает docs/index.html для GitHub Pages из index.html (исходника артефакта).

index.html пишется без <!doctype>/<html>/<head> — их подставляет Claude Artifacts
при публикации. Для обычного хостинга обёртку добавляем здесь.
"""
import re, pathlib

src = pathlib.Path('index.html').read_text(encoding='utf-8')

title = re.search(r'<title>(.*?)</title>', src, re.S).group(1).strip()
head_bits = re.findall(r'^\s*<link rel="(?:preconnect|stylesheet)"[^>]*>\s*$', src, re.M)
body = src
for chunk in [f'<title>{title}</title>'] + head_bits:
    body = body.replace(chunk, '', 1)
body = body.strip('\n')

desc = ('Дизайн-концепт нового интерфейса сайта банка «Ноосфера»: вклады с калькулятором, '
        'показатели отчётности и офисы по меридианам. Не официальный сайт банка.')

doc = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'><circle cx='20' cy='20' r='17' fill='none' stroke='%23363584' stroke-width='2'/><ellipse cx='20' cy='20' rx='7' ry='17' fill='none' stroke='%23363584' stroke-width='1.4'/><path d='M3 20h34' stroke='%23363584' stroke-width='1.4'/><circle cx='20' cy='20' r='3' fill='%2396661F'/></svg>">
{chr(10).join(b.strip() for b in head_bits)}
</head>
<body>
{body}
</body>
</html>
"""
pathlib.Path('docs/index.html').write_text(doc, encoding='utf-8')
print('docs/index.html:', len(doc), 'bytes')
