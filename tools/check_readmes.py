"""Check applied bilingual root READMEs using only the Python 3 standard library.

Usage: python tools/check_readmes.py path/to/repository [more/repositories ...]
External URLs, historical reference documents and templates are not checked.
"""
import argparse
import html
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

SECTIONS = [
    ('Overview', 'Visão geral'), ('Features', 'Funcionalidades'),
    ('Getting started', 'Primeiros passos'), ('Configuration', 'Configuração'),
    ('Documentation', 'Documentação'), ('WPPConnect ecosystem', 'Ecossistema WPPConnect'),
    ('Support the project', 'Apoie o projeto'), ('Contributing', 'Como contribuir'),
    ('Community and support', 'Comunidade e suporte'), ('License', 'Licença'),
]
NAV = ['**English** | [Português (Brasil)](./README.pt-BR.md)',
       '[English](./README.md) | **Português (Brasil)**']


def prose(text):
    return re.sub(r'(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1\s*$', '', text)


def slug(value):
    value = html.unescape(re.sub(r'<[^>]+>', '', value)).strip().lower()
    value = re.sub(r'[`*_~]', '', value)
    return ''.join(c for c in value if c in '-_ ' or unicodedata.category(c)[0] in 'LN').replace(' ', '-')


def anchors(text):
    result = set(re.findall(r'\bid=["\']([^"\']+)', text))
    seen = {}
    for title in re.findall(r'(?m)^#{1,6}\s+(.+?)\s*#*$', prose(text)):
        key = slug(title)
        index = seen.get(key, 0)
        result.add(key + ('-' + str(index) if index else ''))
        seen[key] = index + 1
    return result


def destinations(text):
    body = prose(text)
    # Balanced parentheses cover common Markdown paths and URLs.
    for match in re.finditer(r'\]\((<?(?:[^\s()]|\([^)]*\))+>?)', body):
        yield match[1].strip('<>')
    for match in re.finditer(r'\b(?:href|src|srcset)=["\']([^"\']+)', body):
        yield html.unescape(match[1])


def check_links(path):
    errors = []
    for dest in destinations(path.read_text(encoding='utf-8')):
        parts = urlsplit(dest)
        if parts.scheme or parts.netloc:
            continue
        target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        if not target.exists():
            errors.append('missing local target: ' + dest)
        elif parts.fragment and target.suffix.lower() in ['.md', '.mdx']:
            if unquote(parts.fragment) not in anchors(target.read_text(encoding='utf-8')):
                errors.append('missing local anchor: ' + dest)
    return errors


def check_repository(root):
    errors, texts = [], []
    for lang, filename in enumerate(['README.md', 'README.pt-BR.md']):
        path = root / filename
        if not path.is_file():
            errors.append(filename + ': missing file')
            continue
        text = path.read_text(encoding='utf-8')
        texts.append(text)
        if text.splitlines()[0] != NAV[lang]:
            errors.append(filename + ': incorrect language selector')
        if chr(0x2014) in text:
            errors.append(filename + ': forbidden U+2014 separator')
        if re.search(r'\{\{.+?\}\}|\b(?:TODO|TBD|PLACEHOLDER)\b|<YOUR[_ -]|<PROJECT[_ -]', text):
            errors.append(filename + ': unresolved placeholder')
        headings = re.findall(r'(?m)^## (.+)$', prose(text))
        expected = [pair[lang] for pair in SECTIONS]
        # Configuration is optional, but must be omitted in both languages.
        if expected[3] not in headings:
            expected.pop(3)
        if [h for h in headings if h in expected] != expected:
            errors.append(filename + ': required section order/inclusion differs')
        for match in re.finditer(r'!\[([^\]]*)\]\(', prose(text)):
            if not match[1].strip():
                errors.append(filename + ': empty image alt text')
        for match in re.finditer(r'<img\b[^>]*>', prose(text)):
            if not re.search(r'\balt=["\'][^"\']+["\']', match[0]):
                errors.append(filename + ': missing HTML image alt text')
        if len(re.findall(r'(?m)^```', text)) % 2:
            errors.append(filename + ': unbalanced fenced code')
        errors.extend(filename + ': ' + e for e in check_links(path))
    if len(texts) == 2:
        blocks = [re.findall(r'(?ms)^```[^\n]*\n(.*?)^```', t) for t in texts]
        if blocks[0] != blocks[1]:
            errors.append('paired fenced examples differ; review technical equivalence')
        for en, pt in SECTIONS:
            if ('## ' + en + '\n' in texts[0]) != ('## ' + pt + '\n' in texts[1]):
                errors.append('paired section presence differs: ' + en)
    return {'repository': str(root.resolve()), 'ok': not errors, 'errors': errors}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repositories', nargs='+', type=Path)
    args = parser.parse_args()
    results = [check_repository(p) for p in args.repositories]
    print(json.dumps(results, ensure_ascii=True, indent=2))
    sys.exit(0 if all(r['ok'] for r in results) else 1)
