#!/usr/bin/env python3
"""사이트 안 끊긴 주소 검사(2026-12-24). 만들어진 페이지의 href·src 를 구글처럼 실제 주소로 풀어, 저장소에 없는 파일을 가리키면 알려 준다.
계기: <link href="feed.xml"> 이 기사 페이지에서 /news/feed.xml 로 읽혀 서치콘솔 404 발생. 사용: python3 _src/link_check.py [루트]  (끊긴 주소가 있으면 종료코드 1)"""
import re, glob, os, sys
from urllib.parse import urljoin, urlparse, unquote
def check(root='.', site='https://petlusnews.com/', prefix=''):
    bad = {}; host = urlparse(site).netloc
    for f in glob.glob(os.path.join(root, '**', '*.html'), recursive=True):
        rel = os.path.relpath(f, root).replace(os.sep, '/')
        if rel.startswith(('_', '.git')): continue
        s = re.sub(r'<script\b.*?</script>|<!--.*?-->', '', open(f, encoding='utf-8', errors='replace').read(), flags=re.S)
        for h in re.findall(r'\s(?:href|src)="([^"#]+)', s):
            if '{' in h or '$' in h: continue
            u = urlparse(urljoin(site + prefix + rel, h.replace('&amp;', '&').strip()))
            if u.scheme not in ('http', 'https') or u.netloc != host: continue
            p = unquote(u.path)
            if prefix and not p.startswith('/' + prefix): continue
            p = p[len('/' + prefix):] if prefix else p.lstrip('/')
            if p == '' or p.endswith('/'): p += 'index.html'
            if not os.path.exists(os.path.join(root, p)) and not os.path.exists(os.path.join(root, p + '.html')): bad.setdefault(p, []).append(rel)
    return bad
if __name__ == '__main__':
    b = check(sys.argv[1] if len(sys.argv) > 1 else '.', *(sys.argv[2:4]))
    for p, v in list(b.items())[:20]: print(f'⛔ 없는 주소 {p} ← {len(v)}쪽 (예: {v[0]})')
    print('✅ 끊긴 주소 0' if not b else f'⛔ 끊긴 주소 {len(b)}개'); sys.exit(1 if b else 0)
