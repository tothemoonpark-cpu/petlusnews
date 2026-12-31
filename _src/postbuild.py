import re,os,glob,shutil
import sys
SRC=sys.argv[1] if len(sys.argv)>1 else '/home/claude/jj/site'; OUT=sys.argv[2] if len(sys.argv)>2 else '/home/claude/jj/site_out'
tpl=open(f'{SRC}/about.html',encoding='utf-8').read()
tpl=tpl.replace('<a href="editorial.html">편집규약</a><a href="corrections.html">정정·반론보도</a><a href="contact.html">제보·광고·제휴</a><a href="terms.html">이용약관·저작권</a>','')
head,rest=tpl.split('<article class="doc">',1)
_,foot=rest.split('</article>',1)
PAGES={
'editorial.html':('편집규약','펫러스뉴스가 기사를 쓰고 고치는 원칙.','''<h2>편집규약</h2>
<p>펫러스뉴스는 반려동물의 건강·행동·생활과 펫로스를 다루는 인터넷신문입니다. 아래 원칙으로 기사를 쓰고 고칩니다.</p>
<h3>1. 출처와 사실 확인</h3>
<p>건강·행동 기사는 학술지 논문, 학회 지침, 공공기관 자료 같은 1차 출처를 밝힙니다.</p>
<p>연구를 소개할 때는 연구 대상과 나라, 발표 연도, 숫자의 분모를 함께 적고, 연구가 말하지 않은 것을 덧붙이지 않습니다.</p>
<p>개와 고양이처럼 종이 다른 동물의 사실은 섞어 쓰지 않습니다.</p>
<p>기사 첫머리의 짧은 장면은 이해를 돕기 위해 편집부가 구성한 것입니다. 실제 사례를 쓸 때는 취재한 사실임을 기사 안에 밝힙니다.</p>
<h3>2. 의료 정보의 한계</h3>
<p>기사는 진단과 치료를 대신하지 않습니다. 약 이름과 용량을 권하지 않습니다.</p>
<p>아픈 반려동물은 동물병원 진료가 먼저입니다. 응급일 수 있는 증상은 기사 안에서 병원에 가야 한다고 분명히 적습니다.</p>
<h3>3. 펫로스 기사</h3>
<p>떠난 반려동물을 둔 보호자의 슬픔을 병으로 단정하거나 축소하지 않습니다.</p>
<p>죽음과 자해를 다룰 때는 방법과 수단을 자세히 쓰지 않고, 도움을 받을 수 있는 상담 창구를 기사 끝에 안내합니다.</p>
<h3>4. 광고와 기사의 구분</h3>
<p>광고와 협찬은 기사와 분명히 구분해 「광고」 또는 「협찬」으로 표시합니다. 광고주나 협찬 사실이 기사 내용에 영향을 주지 않도록 합니다.</p>
<h3>5. 이해관계 공개</h3>
<p>발행인이 쓴 책, 강연, 칼럼, 운영하는 활동을 기사에서 다룰 때는 발행인과의 관계를 밝힙니다.</p>
<h3>6. 오류의 정정</h3>
<p>사실 오류가 확인되면 지체 없이 고치고, 고친 내용과 날짜를 기사 안에 밝힙니다. 정정·반론 보도 청구는 <a href="corrections.html">정정·반론보도 안내</a>를 따릅니다.</p>
<h3>7. 이미지</h3>
<p>기사에 쓰는 이미지는 직접 만들었거나 사용 허락을 받은 것만 씁니다.</p>
<p class="small">시행일: 2026년 10월 26일</p>'''),
'corrections.html':('정정·반론보도 안내','펫러스뉴스 기사의 오류 신고와 정정·반론보도 청구 방법.','''<h2>정정·반론보도 안내</h2>
<p>펫러스뉴스 기사에 사실과 다른 내용이 있거나 보도로 권리를 침해받았다고 생각하시면 아래 방법으로 알려 주세요.</p>
<h3>1. 오류 신고</h3>
<p>기사의 사실 오류, 숫자·출처의 착오는 이메일 tothemoon_park@naver.com 으로 알려 주세요. 기사 제목과 주소, 어느 부분이 어떻게 다른지 근거와 함께 적어 주시면 빠르게 확인합니다.</p>
<p>확인되면 기사를 고치고, 고친 내용과 날짜를 기사 안에 밝힙니다.</p>
<h3>2. 정정·반론보도 청구</h3>
<p>「언론중재 및 피해구제 등에 관한 법률」에 따른 정정보도·반론보도 청구는 발행인에게 서면으로 하며, 다음 내용을 적어 주세요.</p>
<p>1. 청구인의 성명, 주소, 전화번호</p>
<p>2. 정정 또는 반론을 청구하는 보도의 내용(기사 제목과 주소)</p>
<p>3. 청구하는 이유</p>
<p>4. 청구하는 정정보도문 또는 반론보도문</p>
<p>보낼 곳: 부산광역시 동래구 금강로131번길 41 펫러스뉴스 발행인 앞, 또는 tothemoon_park@naver.com</p>
<h3>3. 처리 절차</h3>
<p>청구를 받은 날부터 3일 이내에 수용 여부를 알려 드립니다.</p>
<p>수용하면 청구를 받은 날부터 7일 이내에 정정보도문을 게재하고, 내용과 크기는 청구인과 협의합니다.</p>
<p>수용하지 못하는 경우에는 그 사유를 함께 알려 드립니다. 이견이 있으시면 언론중재위원회(<a href="https://www.pac.or.kr" rel="noopener">pac.or.kr</a>)에 조정을 신청하실 수 있습니다.</p>
<p class="small">이 안내는 법 조문을 쉽게 옮긴 것으로, 구체적인 요건과 기간은 법령이 정한 대로 적용합니다.</p>
<p class="small">시행일: 2026년 10월 26일</p>'''),
'contact.html':('제보·광고·제휴 문의','펫러스뉴스 제보, 보도자료, 광고·제휴 문의 방법.','''<h2>제보·광고·제휴 문의</h2>
<h3>기사 제보</h3>
<p>반려동물의 건강, 행동, 생활, 펫로스와 관련해 알리고 싶은 이야기나 확인이 필요한 소식이 있으면 이메일 tothemoon_park@naver.com 으로 보내 주세요.</p>
<p>제보하실 때 확인할 수 있는 근거(자료, 출처, 날짜)를 함께 보내 주시면 도움이 됩니다.</p>
<p>제보자의 신원은 본인의 동의 없이 공개하지 않습니다. 자세한 내용은 <a href="privacy.html">개인정보처리방침</a>을 봐 주세요.</p>
<h3>보도자료</h3>
<p>동물병원, 학회, 연구기관, 지자체, 기업의 보도자료도 같은 주소로 받습니다. 기사 게재 여부와 내용은 편집 원칙에 따라 발행인이 정하며, 보도자료를 받았다고 해서 게재가 보장되지는 않습니다.</p>
<h3>광고·협찬</h3>
<p>광고와 협찬은 기사와 구분해 「광고」 또는 「협찬」으로 표시합니다. 청소년에게 유해한 광고와 의학적 효능을 과장하거나 진료를 대신하는 것처럼 보이게 하는 광고는 싣지 않습니다.</p>
<p>매체 정보, 수락 기준, 표시 방식은 <a href="advertise.html">광고·제휴 문의</a> 페이지에 있습니다.</p>
<h3>콘텐츠 제휴</h3>
<p>기사 인용과 재게재, 공동 기획에 관한 문의도 받습니다. 출처 표시 조건은 <a href="terms.html">이용약관·저작권</a>을 봐 주세요.</p>
<h3>연락처</h3>
<p>이메일 tothemoon_park@naver.com · 전화 0508-4804-2257</p>
<p>주소 부산광역시 동래구 금강로131번길 41</p>'''),
'terms.html':('이용약관·저작권','펫러스뉴스 이용 조건과 기사 저작권, 인용 기준.','''<h2>이용약관·저작권</h2>
<h3>1. 이용 조건</h3>
<p>펫러스뉴스는 회원가입 없이 누구나 기사를 읽을 수 있습니다. 이용자는 기사를 개인적으로 읽고 공유할 수 있습니다.</p>
<h3>2. 저작권</h3>
<p>펫러스뉴스가 쓴 기사와 이미지의 저작권은 펫러스뉴스에 있습니다. 허락 없는 전재, 복사, 배포, 편집은 금지됩니다.</p>
<h3>3. 인용과 링크</h3>
<p>기사의 일부를 인용할 때는 출처(펫러스뉴스)와 기사 주소를 분명히 밝히고, 인용하는 분량은 정당한 범위로 제한해 주세요.</p>
<p>기사 주소로 거는 링크는 자유롭게 하셔도 됩니다.</p>
<h3>4. 건강 정보 안내</h3>
<p>기사의 건강 정보는 일반 정보이며 진단과 치료를 대신하지 않습니다. 아픈 반려동물은 동물병원 진료가 먼저입니다. 기사 정보를 따르다 생긴 결과는 수의사의 진료를 대신하지 않습니다.</p>
<h3>5. 외부 링크</h3>
<p>기사에 연결한 외부 사이트의 내용과 운영은 해당 사이트의 책임이며, 펫러스뉴스는 그 내용을 보증하지 않습니다.</p>
<h3>6. 문의</h3>
<p>이용 약관에 관한 문의는 tothemoon_park@naver.com 으로 보내 주세요.</p>
<p class="small">시행일: 2026년 10월 26일</p>'''),'advertise.html':('광고·제휴 문의','펫러스뉴스 광고·제휴 문의. 발행인 소개, 매체 소개, 광고 수락 기준, 광고 표시 방식, 문의 방법.','''<h2>광고·제휴 문의</h2>
<p>펫러스뉴스는 반려동물의 건강·행동·생활과 펫로스를 다루는 인터넷신문입니다.</p>
<p>이 페이지는 광고, 협찬, 제휴를 검토하시는 분께 매체 정보와 수락 기준을 안내합니다.</p>
<p>기사 제보와 보도자료는 <a href="contact.html">제보·광고·제휴 문의</a>를 봐 주세요.</p>

<h3>발행인</h3>
<p>발행인·편집인은 수의사이자 작가인 박근필입니다.</p>
<p>동물병원에서 근무하는 임상 수의사이며, 20년 가까이 임상 현장에서 일했습니다.</p>
<p>반려동물과 사람 이야기를 다룬 책 6권을 냈고, 칼럼과 강연, 방송으로 독자를 만나 왔습니다.</p>
<p>자세한 이력은 <a href="publisher.html">발행인 소개</a>에 있습니다.</p>

<h3>매체 소개</h3>
<p>제호 펫러스뉴스(PETLUS NEWS), 등록번호 부산 아00711, 등록일 2026년 10월 22일입니다.</p>
<p>건강 정보는 학술지 논문, 학회 지침, 공공기관 자료 같은 1차 출처를 밝혀 씁니다.</p>
<p>진단과 치료를 대신하지 않으며, 아픈 반려동물은 동물병원 진료가 먼저라고 기사에 분명히 적습니다.</p>
<p>원칙은 <a href="editorial.html">편집규약</a>에, 오류 신고와 정정 절차는 <a href="corrections.html">정정·반론보도 안내</a>에 있습니다.</p>

<h3>다루는 주제와 독자</h3>
<p>주제는 건강, 영양, 행동, 생활, 펫로스 다섯 분야입니다.</p>
<p>반려동물과 함께 사는 보호자, 그리고 반려동물을 떠나보내고 슬픔을 겪는 보호자를 위한 기사를 씁니다.</p>
<p>독자 구성(나이, 지역, 기기)은 아직 측정하지 않았습니다.</p>
<p>측정 뒤에 이 페이지에 공개합니다.</p>

<h3>기사 수와 발행 주기</h3>
<p>매일 1건 발행을 원칙으로 합니다.</p>
<p>모든 기사는 게재 전에 인용한 숫자, 출처, 연도, 연구 대상을 원문과 대조하고, 교차 검수를 거칩니다.</p>
<p>누적 기사 수: {{ARTICLE_COUNT}}건({{ARTICLE_DATE}} 기준)</p>

<h3>방문 통계</h3>
<p>월 방문자 수: 집계 후 공개</p>
<p>월 페이지뷰: 집계 후 공개</p>
<p>검색 유입 비율: 집계 후 공개</p>
<p>집계 방식과 기준 기간도 함께 밝히겠습니다.</p>

<h3>광고 수락 기준</h3>
<p>받는 광고: 품질에 하자가 없다고 확인된 제품과 서비스의 소개, 배너 광고, 「광고」로 표시한 스폰서 기사입니다.</p>
<p>품질 확인 절차: 광고주가 인허가, 인증서, 시험성적서 같은 근거 자료를 제출합니다.</p>
<p>발행인이 제출된 자료와 제품 정보를 대조하고, 확인되지 않으면 게재하지 않습니다.</p>
<p>받지 않는 광고: 청소년에게 유해한 광고, 의학적 효능을 과장하거나 진료를 대신하는 것처럼 보이게 하는 광고, 품질을 확인할 수 없는 제품의 광고입니다.</p>
<p>맡지 않는 일: 영상 제작 전체를 위탁받는 일은 하지 않습니다.</p>
<p>완성된 콘텐츠를 게재하거나, 발행인이 직접 출연하는 형태만 협의합니다.</p>
<p>노출하지 않는 것: 발행인이 근무하는 동물병원의 이름과 로고는 광고물과 홍보 자료에 넣지 않습니다.</p>
<p>광고주는 기사의 내용과 결론을 사전에 검토하거나 고칠 수 없습니다.</p>
<p>광고는 광고로만 실리고, 기사 안에 섞이지 않습니다.</p>
<p>광고 금액은 단가표로 정해 두지 않았습니다.</p>
<p>광고 형태와 역할이 정해진 뒤에 알려 드립니다.</p>

<h3>광고 표시 방식</h3>
<p>광고와 협찬은 기사와 구분해 맨 위에 「광고」 또는 「협찬」이라고 분명히 표시합니다.</p>
<p>제목에도 「[광고]」 또는 「[협찬]」을 붙입니다.</p>
<p>광고 기사에는 광고주의 이름을 적고, 광고가 아닌 기사에는 광고주 이름을 넣지 않습니다.</p>
<p>발행인과 이해관계가 있는 제품을 기사에서 다룰 때는 그 관계를 밝힙니다.</p>

<h3>문의 방법</h3>
<p>이메일 tothemoon_park@naver.com 으로 보내 주세요.</p>
<p>회사 또는 단체 이름, 담당자, 광고 제품이나 서비스, 원하시는 형태(배너, 스폰서 기사, 제휴), 희망 기간을 적어 주시면 검토에 도움이 됩니다.</p>
<p>검토 후 회신드립니다.</p>
<p class="small">시행일: 2026년 10월 29일</p>'''),

}
def mk(fn,title,desc,body):
    h=head
    h=re.sub(r'<title>.*?</title>',f'<title>{title} — 펫러스뉴스</title>',h)
    h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',h)
    h=h.replace('https://petlusnews.com/about.html',f'https://petlusnews.com/{fn}')
    h=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title} — 펫러스뉴스">',h)
    h=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',h)
    import datetime as _dt
    _n=len(glob.glob(f'{SRC}/news/*.html'))
    _k=_dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9)))
    body=body.replace('{{ARTICLE_COUNT}}',str(_n)).replace('{{ARTICLE_DATE}}',f'{_k.year}년 {_k.month}월 {_k.day}일')
    return h+'<article class="doc">'+body+'</article>'+foot
os.makedirs(OUT,exist_ok=True)
for fn,(t,d,b) in PAGES.items():
    open(f'{OUT}/{fn}','w',encoding='utf-8').write(mk(fn,t,d,b))
# 404
body404='<h2>페이지를 찾을 수 없습니다</h2><p>주소가 바뀌었거나 없어진 페이지입니다.</p><p><a href="/">펫러스뉴스 첫 화면으로 가기</a></p>'
h404=mk('404.html','페이지를 찾을 수 없습니다','요청한 페이지를 찾을 수 없습니다.',body404)
h404=h404.replace('href="style.css"','href="/style.css"').replace('href="./"','href="/"')
h404=h404.replace('<link rel="canonical" href="https://petlusnews.com/404.html">','<meta name="robots" content="noindex">')
open(f'{OUT}/404.html','w',encoding='utf-8').write(h404)
# patch footers & about contact
NEWLINKS=[('editorial.html','편집규약'),('corrections.html','정정·반론보도'),('contact.html','제보·광고·제휴'),('advertise.html','광고·제휴 문의'),('terms.html','이용약관·저작권')]
def patch(path,rel):
    s=open(path,encoding='utf-8').read()
    pre='../' if rel.startswith('news/') else ''
    pat=f'<a href="{pre}privacy.html">개인정보처리방침</a></div>'
    if pat not in s and f'{pre}terms.html">이용약관' in s: return s
    assert pat in s,(path)
    add=''.join(f'<a href="{pre}{u}">{n}</a>' for u,n in NEWLINKS)
    s=s.replace(pat,f'<a href="{pre}privacy.html">개인정보처리방침</a>{add}</div>')
    return s
files=[os.path.relpath(p,SRC) for p in glob.glob(f'{SRC}/*.html')+glob.glob(f'{SRC}/news/*.html')]
for rel in files:
    s=patch(f'{SRC}/{rel}',rel)
    if rel=='about.html' and '편집규약</a>, <a href="corrections.html">' not in s:
        s=s.replace('<p>제보·정정 요청·문의: tothemoon_park@naver.com</p>','<p>제보·정정 요청·문의: tothemoon_park@naver.com</p>\n<p>자세한 원칙과 절차는 <a href="editorial.html">편집규약</a>, <a href="corrections.html">정정·반론보도 안내</a>, <a href="contact.html">제보·광고·제휴 문의</a>, <a href="terms.html">이용약관·저작권</a>에 있습니다.</p>')
    os.makedirs(os.path.dirname(f'{OUT}/{rel}') or OUT,exist_ok=True)
    open(f'{OUT}/{rel}','w',encoding='utf-8').write(s)
for fn in list(PAGES)+['404.html']:
    p=f'{OUT}/{fn}'
    _n=patch(p,fn)
    open(p,'w',encoding='utf-8').write(_n)
# sitemap + llms
sm=open(f'{SRC}/sitemap.xml',encoding='utf-8').read()
new=''.join(f'<url><loc>https://petlusnews.com/{u}</loc></url>' for u,_ in NEWLINKS)
sm=sm if 'editorial.html' in sm else (sm.replace('</urlset>',new+'</urlset>') if '</urlset>' in sm else sm)
open(f'{OUT}/sitemap.xml','w',encoding='utf-8').write(sm)
ll=open(f'{SRC}/llms.txt',encoding='utf-8').read()
ll=ll if 'editorial.html' in ll else ll.replace('- 문의: tothemoon_park@naver.com','- 편집규약: https://petlusnews.com/editorial.html\n- 정정·반론보도: https://petlusnews.com/corrections.html\n- 제보·광고·제휴: https://petlusnews.com/contact.html\n- 이용약관·저작권: https://petlusnews.com/terms.html\n- 문의: tothemoon_park@naver.com')
open(f'{OUT}/llms.txt','w',encoding='utf-8').write(ll)
# --- SEO 후처리(2026-11-05): 페이지마다 h1 한 개, 짧은 meta description 보강 ---
def _seo_fix(base):
    import html as _h
    SUF_ART=' 현직 수의사 박근필이 논문과 공식 자료로 사실을 대조해 쓴 펫러스뉴스 기사입니다.'
    SUF_PG=' 수의사가 만드는 반려동물·펫로스 전문 인터넷신문 펫러스뉴스입니다.'
    for fp in glob.glob(base+'/*.html')+glob.glob(base+'/news/*.html'):
        rel=os.path.relpath(fp,base).replace(os.sep,'/')
        if rel.startswith('google') or rel=='404.html': continue
        h=open(fp,encoding='utf-8').read(); o=h
        if rel=='index.html':
            h=h.replace('<p class="name">펫러스뉴스</p>','<h1 class="name">펫러스뉴스</h1>',1)
        else:
            h=h.replace('<p class="name">펫러스뉴스</p>','<div class="name">펫러스뉴스</div>',1)
            if '<h1' not in h:
                m=re.search(r'<h2(?![^>]*class="latest")([^>]*)>(.*?)</h2>',h,re.S)
                if not m: m=re.search(r'<h2([^>]*)>(.*?)</h2>',h,re.S)
                if m: h=h[:m.start()]+'<h1'+m.group(1)+'>'+m.group(2)+'</h1>'+h[m.end():]
        m=re.search(r'<meta name="description" content="([^"]*)">',h)
        if m and len(_h.unescape(m.group(1)))<70:
            d=m.group(1); n=d+(SUF_ART if rel.startswith('news/') else SUF_PG)
            if len(_h.unescape(n))<70: n+=' 반려동물과 보호자를 위해 수의학 근거를 대조해 전합니다.'
            h=h.replace('content="'+d+'"','content="'+n+'"')
        if h!=o: open(fp,'w',encoding='utf-8').write(h)
_seo_fix(OUT)
print(sorted(os.listdir(OUT)))
