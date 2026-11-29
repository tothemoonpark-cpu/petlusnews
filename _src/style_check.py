import re,glob,sys
BAD=re.compile(r'(으시죠|시죠|셨죠|으신가요|보셨나요|셨나요|계시죠|아시죠)\?|(?:습니다|ㅂ니다|합니다|입니다|세요|하세요|해요|어요|아요|예요|이에요|네요|죠|까요|나요|가요|래요)[.?!]|(?:습니다|ㅂ니다|세요|해요|어요|아요|예요|죠)\s*$')
def body_of(t):
    p=t.split('\n---\n',1)
    return p[1] if t.startswith('---') and len(p)==2 else t
def check(t):
    out=[]
    b=body_of(t)
    b=re.sub(r'「[^」]*」','',b); b=re.sub(r'"[^"]*"','',b); b=re.sub(r'“[^”]*”','',b)
    for ln in b.split('\n'):
        s=ln.strip()
        if not s or s.startswith(('#','!','[','|','>','http')): continue
        for sent in re.split(r'(?<=[.?!])\s+',s):
            if BAD.search(sent): out.append(sent[:100])
    return out
if __name__=='__main__':
    bad=0
    for pat in sys.argv[1:]:
        for f in sorted(glob.glob(pat)):
            r=check(open(f,encoding='utf-8').read())
            if r:
                bad+=1; print('✗',f.split('/')[-1][:40],len(r)); [print('   ',x) for x in r[:3]]
    print('문제 파일',bad)
