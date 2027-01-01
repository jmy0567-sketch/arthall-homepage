# 신불당아트센터 M갤러리 홈페이지 만들기
# 사용: python -X utf8 mgallery/build.py  → mgallery/*.html (한국어) + en/ ja/ zh/ (영어·일본어·중국어) 다시 생성
# 구조: 갤러리현대식(메뉴 4개, 첫 화면 전시 사진, 이름 목록, 정사각 회색 칸 작품, 전시 탭)
#     + PKM식(작품 한 점씩 크게 넘겨 보기 + 작품마다 문의, 한·영 소개, 작가별 전시 목록)
# 작품 목록 = works.json (작가별 [제목, 재료, 크기, 연도]), 사진 = img/<작가>-NN.jpg 순서대로, 크기 = dims.json
# 번역 = i18n.py. 사실은 공식 홈페이지(신불당아트센터.com /310 /311 /389)와 대표님 확인값만 쓴다.
import json, os, html, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n import LANGS, LANG_LABEL, HTML_LANG, OG_LOCALE, UI, ARTIST_T, CV_HEAD, CV_EN, EX_T, WHO_T, WHERE_T

import kimyh as KY
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, 'works.json'), encoding='utf-8'))
DIMS = json.load(open(os.path.join(HERE, 'dims.json'), encoding='utf-8'))
PIXEL = '<!-- Meta Pixel -->\n<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version=\'2.0\';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,\'script\',\'https://connect.facebook.net/en_US/fbevents.js\');fbq(\'init\',\'1019642477266997\');fbq(\'track\',\'PageView\');</script>\n<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=1019642477266997&ev=PageView&noscript=1" alt=""></noscript>\n'
BASE = 'https://jmy0567-sketch.github.io/arthall-homepage/mgallery/'
OFFICIAL = 'http://www.xn--ok1b63rk1c60br1eixzmoc.com/'
# 아트시(해외 판매) 작가 페이지. 박상국·고성희는 아트시에 올라가면 주소 추가. 가격이 달러로 보여서 외국어 페이지에만 링크
ARTSY = {'kong': 'https://www.artsy.net/artist/eunjee-kong', 'yi': 'https://www.artsy.net/artist/jeongsik-yi', 'park': 'https://www.artsy.net/artist/park-sang-kuk'}
ARTSY_GAL = 'https://www.artsy.net/partner/shinbuldang-art-center'
ARTSY_KONG_SHOW = 'https://www.artsy.net/show/shinbuldang-art-center-eunjee-kong-online-viewing-room'
# 11/11 대표님: 공은지 전시 끝난 뒤 아트시 온라인 전시(~12/31) 안내
HERO_ONLINE = {
 'ko': ('온라인 전시 중', '2층 전시 2026. 11. 6 – 11. 12 · 아트시 온라인 전시 12. 31까지', '아트시에서 작품 27점 보기 →'),
 'en': ('Online Viewing Room', 'Gallery show Nov 6 – 12, 2026 · Online on Artsy through Dec 31', 'View all 27 works on Artsy →'),
 'ja': ('オンライン展示中', '2階展示 2026. 11. 6 – 11. 12 · Artsyオンライン展示 12. 31まで', 'Artsyで全27点を見る →'),
 'zh': ('线上展览中', '2楼展览 2026. 11. 6 – 11. 12 · Artsy线上展览至12. 31', '在Artsy查看全部27件作品 →'),
}
ARTSY_T = {'en': 'View & buy on Artsy', 'ja': 'Artsyで作品を見る・購入する', 'zh': '在 Artsy 查看与购买'}
VIDEO = {'park': ('park-docent-wide.mp4', 'park-docent-wide.jpg', '작품 해설 영상 · 〈뜻밖에 화성인을 만나다〉'),
         'kong': ('kong-docent-wide.mp4', 'kong-docent-wide.jpg', '작품 해설 영상 · 〈Fist of victory〉'),
         'yi': ('yi-docent-wide.mp4', 'yi-docent-wide.jpg', '작품 해설 영상 · 〈길찾기〉')}
KAKAO = 'https://pf.kakao.com/_vaDxeX'
FRIEND = {'ko': '카카오톡 채널 친구 추가 · 새 전시 소식 받기', 'en': 'Add us on KakaoTalk for new exhibitions', 'ja': 'カカオトークで友だち追加 · 新しい展示のお知らせ', 'zh': '添加KakaoTalk好友 · 获取新展讯'}
NAVER_MAP = 'https://map.naver.com/p/search/%EC%8B%A0%EB%B6%88%EB%8B%B9%EC%95%84%ED%8A%B8%EC%84%BC%ED%84%B0'
KAKAO_MAP = 'https://map.kakao.com/?q=%EC%B2%9C%EC%95%88%20%EB%B6%88%EB%8B%B934%EA%B8%B8%203-16'
NOINDEX = False  # 11/08 대표님 OK로 검색 공개. 다시 숨기려면 True
E = html.escape
def ver(f):  # 파일이 바뀌면 주소 끝 숫자가 바뀌어 휴대폰이 옛 파일을 안 씀
    return hashlib.md5(open(os.path.join(HERE, 'assets', f), 'rb').read()).hexdigest()[:8]

ARTISTS = [
  dict(id='kong', ko='공은지', en='Eunjee Kong', field='판화 · 회화', rep=23,
       intro='홍익대학교 일반대학원 판화과를 졸업했어요. 실크스크린 판화와 아크릴 회화로 작업하고, 작품이 국립대만미술관·천안시청·호서대학교에 소장되어 있어요.',
       insta='eunjeekong',
       cv={
        '학력': ['2017 홍익대학교 일반대학원 판화과 석사 졸업', '2012 홍익대학교 시각디자인과 졸업'],
        '수상': ['2022 International Biennial Print Exhibit: 2022 R.O.C. 선정', '2022 The 8th NBC MESHTECH Tokyo International Screen Print Biennial 수상 후보', '2021 제1회 필로프린트판화가협회 신진작가공모전 최우수상', '2016 제23회 한국미술국제공모대전 입선', '2016 제36회 현대판화가협회 신인공모전 입선'],
        '개인전': ['2024 3월의 작가 – 공은지 초대전 (신불당아트센터 M스테이션, 천안)', '2023 치유의 형태 (신불당아트센터 M갤러리, 천안)', '2022 RED STARE (갤러리밈, 서울)', '2019 WHERE I STAND (갤러리밈, 서울)'],
        '그룹전': ['2025 이쪽과 저쪽 – 이정식·공은지 2인전 (M갤러리, 천안)', '2024 홍미원 창립전 (리각미술관, 천안)', '2024 청춘찬가 아트페스타 (노들섬갤러리, 서울)', '2024 유유유프로젝트 – 즐거운 미술여행 (임립미술관, 공주)', '2024 하늘 아래 어울림 – 천안작가 42인 초대전 (호서대 아산캠퍼스 갤러리)', '2024 당신의 안뇽 (M갤러리, 천안)', '2023 STAY – 삼원아트스폰서십 5기 그룹전 (삼원갤러리, 서울)', '2022 International Biennial Print Exhibit (국립대만미술관, 타이중)', '2022 The Exchange Exhibition of Korean and Thai Contemporary Prints (한국문화원, 방콕)', '2022 NBC Meshtec Tokyo Screen Print Biennial (도쿄)', '그 외 다수'],
        '작품 소장': ['국립대만미술관, 천안시청, 호서대학교'],
       }),
  dict(id='yi', ko='이정식', en='Jeongsik YI', field='회화 · 먹, 아크릴', rep=3,
       intro='단국대학교에서 동양화를 공부했어요. 먹과 아크릴로 산과 길을 그리고, 작품이 천안시립미술관·천안시청 등에 소장되어 있어요. 2013년 충남미술대전 대상을 받았어요.',
       insta='jiwoo_yijeongsik',
       cv={
        '학력': ['2018 단국대학교 대학원 회화과 동양화전공 졸업', '2016 단국대학교 예술대학 동양화과 졸업'],
        '수상': ['2018 도솔미술대전 최우수상', '2017 전국대학미술공모전 특선', '2016 문경새재휘호대회 특선', '2015 추사휘호대회 특선', '2014 남농미술대전 특선', '2013 충남미술대전 대상'],
        '개인전': ['2025 Circulation (명동갤러리, 천안)', '2024 헤테로토피아 (M갤러리, 천안)', '2023 There (M갤러리, 천안)', '2022 산수플랫폼展 (갤러리산책, 아산)', '2021 Start over (서북갤러리, 천안) · 유전-교차점 (문화상회다담, 수원)', '2019 Exodus (삼거리갤러리, 천안)', '2017 낮은음자리 (갤러리미술세계, 서울)'],
        '그룹전': ['2026 검은산 붉은몸 2인전 (홍대 아트앤디자인밸리, 서울)', '2026 五人五色, 한곳에 머물다 (헤라스아트, 서울)', '2025 이쪽과 저쪽 2인전 (M갤러리, 천안)', '2024 당신의 안뇽 (M갤러리, 천안)', '2024 Light, Color, Line (몸갤러리, 서울)', '2023 관계도시 유동하는 미래 (천안시립미술관)', '2023 천안비전23 (리각미술관, 천안)', '2018 아시아프 (동대문DDP, 서울) 외 다수'],
        '작품 소장': ['천안시립미술관, 대전검찰청 천안지검, 충청남도 홍성군청, 천안시청'],
        '현재': ['대한민국전통예술전승원 이사, 한국미술협회 청년분과 부위원장'],
       }),
  dict(id='park', ko='박상국', en='Park Sang Kuk', field='회화 · 아크릴 추상', rep=8,
       intro='한남대학교 미술교육과와 같은 대학 일반대학원 미술과를 졸업했어요. 개인전을 13회 열었고, 대한민국미술대전·단원미술대상전 심사위원을 지냈어요. 지금 연작은 「UNEXPECTEDLY MEETING A MARTIAN(뜻밖에 화성인을 만나다)」이에요.',
       insta='',
       cv={
        '학력': ['한남대학교 미술교육과 졸업', '한남대학교 일반대학원 미술과 석사'],
        '개인전': ['개인전 13회, 국내외 초대전 다수', '2026 박상국 초대전 (신불당아트센터 M갤러리, 천안)'],
        '경력': ['단원미술대상전 심사위원 역임', '대한민국미술대전 심사위원 역임', '대전직할시전 초대작가·심사위원·운영위원 역임', '충남미술대전 초대작가·심사위원·운영위원 역임', '나혜석미술공모전 심사위원 역임', '한남대 회화과·미술과 대학원, 남서울대 강사 역임'],
        '현재': ['창형전, 상형전, 한국미술협회, 한국수채화작가회', '갤러리아 백화점 문화센터 서양화 강사'],
       }),
  dict(id='ko', ko='고성희', en='', field='조각 · 유리공예', rep=None, pics=['ko-glass-1', 'ko-glass-2', 'ko-show-2025'],  # 12/12 공식 홈페이지 身體視詩(2025) 전시 페이지의 작품·포스터 사진
       intro='남서울대학교 유리공예 교수이자 조각가예요. 2025년 여름 M갤러리에서 고영환 작가와 2인전 「身體視詩」를 열었어요.',
       insta='', cv={'전시': ['2025 조각가 고성희·고영환 身體視詩 (신불당아트센터 M갤러리, 천안)']}),
]
A = {a['id']: a for a in ARTISTS}

# 전시: (상태, 작가 표시, 제목, 기간, 장소, 관련 작가 id들, 사진, 공식 페이지)
# 12/12 대표님 확정: 2층 AURA(12/10~16) → 고윤지 석사학위 청구전(12/19~27, 12/16 포스터 기준) → 김영환 초대전(12/30~1/29, 12/16 대표님 "포스터대로"). 관람 10:00–20:00.
# 날짜로 자동 전환: 빌드한 날 기준으로 글을 만들고, 페이지 안 ../assets/live.js가 매일 한국 시간으로 다시 고른다.
#   show = 첫 화면에 나오기 시작하는 날, start = 개막(전이면 '예정'), end = 마지막 날(다음 날 지난 전시로)
SCHEDULE = [
  dict(who='+상명대 C&K Photoacademy', title='AURA', when='2026. 12. 10 – 12. 16', where='2층 M갤러리 · 무료 관람', img='aura-1211', show='2026-12-01', start='2026-12-10', end='2026-12-16'),
  dict(who='+고윤지', title='고요하고 또 화려하게', when='2026. 12. 19 – 12. 27', where='2층 M갤러리 · 석사학위 청구전', img='ko-chandelier', show='2026-12-17', start='2026-12-19', end='2026-12-27'),
  dict(who='+천안화랑협회 작가 15인', title='77만원의 감사선물展', when='2026. 12. 21 – 12. 31', where='M갤러리 등 4곳 · 전 작품 77만원(액자 포함, 10호 이하)', img='gift77-poster', show='2026-12-19', start='2026-12-21', end='2026-12-31'),  # 12/21 보도자료 기준(대표님 회장 협회 기획전), 블로그 막혀 홈페이지로
  dict(who='yi', title='이정식 상설전', when='2026. 12. 19 – 12. 29', where='2층 VIP갤러리 · 전속 작가 상설전', img='yi-show-1219', show='2026-12-19', start='2026-12-19', end='2026-12-29'),  # 12/19 대표님 포스터·"김영환전 시작되면 끝"
  dict(who='+김영환(ZERON KIM)', title='환상적 리얼리즘 展', when='2026. 12. 30 – 2027. 1. 29', where='M갤러리·VIP갤러리 · 초대전 · 오프닝 1/4(월) 14:00', place='2층 M갤러리·VIP갤러리', img='kimyh-moonjar', link='zeron-kim.html', opening='2027년 1월 4일(월) 오후 2시', show='2026-12-28', start='2026-12-30', end='2027-01-29',
       press=[('충남일보', 'Chungnam Ilbo', 'http://www.chungnamilbo.co.kr/news/articleView.html?idxno=927306'), ('금강일보', 'Geumgang Ilbo', 'https://www.ggilbo.com/news/articleView.html?idxno=1200033')]),  # 12/23 대표님 '가' 언론 보도 2건(12/16 기사)
]
import datetime as _dt
TODAY = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=9)).strftime('%Y-%m-%d')
def KDATE(d): y, m, dd = d.split('-'); return f'{int(y)}년 {int(m)}월 {int(dd)}일'
def LIVE(): return [x for x in SCHEDULE if x['end'] >= TODAY]  # 1/1 AEO: 끝난 전시 글이 '지금 전시 중'으로 남지 않게(숨김 글도 AI가 읽음)
def _next_day(d): return (_dt.date.fromisoformat(d) + _dt.timedelta(days=1)).isoformat()
EXHIBITIONS = [
  ('past', '+고영환', '공존의 삶', '2026. 11. 13 – 11. 19', 'M갤러리', [], None, None),
  ('past', 'kong', '공은지 기획전시', '2026. 11. 6 – 11. 12', 'M갤러리', ['kong'], None, None),
  ('past', '그룹전', '다시 모이다: 네 번째 모임', '2026. 10. 1 – 10. 10', 'M갤러리', [], None, 'galleryPast'),
  ('past', 'park', '박상국 초대전', '2026. 9. 16 – 9. 28', 'M갤러리', ['park'], None, 'galleryPast'),
  ('past', 'park', '박상국 초대전', '2026. 6. 17 – 6. 30', 'M갤러리', ['park'], None, 'galleryPast'),
  ('past', 'yi,kong', '이쪽과 저쪽', '2025. 9. 24 – 10. 9', 'M갤러리 · 전속작가 2인전', ['yi', 'kong'], None, '337'),
  ('past', 'ko,+고영환', '身體視詩', '2025. 8. 1 – 8. 14', 'M갤러리 · 조각 2인전', ['ko'], None, '324'),
  ('past', '기획전', '여보! 우리집에도 그림 한점 걸까?', '2025. 3. 1 – 4. 15', 'M갤러리 특별 기획전', [], None, '296'),
  ('past', '그룹전', 'M갤러리 5대작가 특별전', '2024. 9. 9 – 9. 22', 'M갤러리', [], None, '256'),
  ('past', 'yi', '헤테로토피아', '2024. 8. 26 – 9. 1', 'M갤러리 · 개인전', ['yi'], None, '253'),
  ('past', 'kong', '3월의 작가 – 공은지 초대전', '2024. 3', 'M스테이션', ['kong'], None, None),
  ('past', 'kong', '치유의 형태', '2023. 7', 'M갤러리 · 개인전', ['kong'], None, None),
  ('past', 'yi', 'There', '2023', 'M갤러리 · 개인전', ['yi'], None, None),
]
STRIP = ['install-room', 'install-merge3', 'install-fists', 'install-pastel']
GUEST = {'고영환': {'ko': '고영환', 'en': 'Ko Younghwan', 'ja': 'コ・ヨンファン', 'zh': 'Ko Younghwan'},
         '상명대 C&K Photoacademy': {'ko': '상명대 C&K Photoacademy', 'en': 'Sangmyung Univ. C&K Photoacademy', 'ja': '祥明大学 C&K Photoacademy', 'zh': '祥明大学 C&K Photoacademy'},
         '고윤지': {'ko': '고윤지', 'en': '고윤지 (Ko Yunji)', 'ja': '고윤지', 'zh': '고윤지'},
         '김영환(ZERON KIM)': {'ko': '김영환(ZERON KIM)', 'en': 'ZERON KIM', 'ja': 'ZERON KIM（キム・ヨンファン）', 'zh': 'ZERON KIM'},
         '천안화랑협회 작가 15인': {'ko': '천안화랑협회 작가 15인', 'en': 'Cheonan Gallery Association · 15 artists', 'ja': '天安画廊協会 · 作家15人', 'zh': '天安画廊协会 · 15位艺术家'}}

# ---- 언어별 도우미 (build_lang에서 L을 바꾼다) ----
L = 'ko'
def T(k): return UI[L][k]
def P(): return '' if L == 'ko' else '../'
def aname(aid): return A[aid]['ko'] if L == 'ko' else ARTIST_T[aid][L][0]
def asub(aid): return (A[aid]['en'] or A[aid]['field']) if L == 'ko' else ARTIST_T[aid][L][1]
def afield(aid): return A[aid]['field'] if L == 'ko' else ARTIST_T[aid][L][1]
def aintro(aid): return A[aid]['intro'] if L == 'ko' else ARTIST_T[aid][L][2]
def tr(d, k): return k if L == 'ko' else d.get(k, {}).get(L, k)
def who(w):
    if w in ('M갤러리 전속 작가', '그룹전', '기획전'): return tr(WHO_T, w)
    return ' · '.join(GUEST[p[1:]][L] if p.startswith('+') else aname(p) for p in w.split(','))
def ex_title(t): return tr(EX_T, t)
def ex_where(w): return tr(WHERE_T, w)
def ex_state(s): return T('now') if s == 'now' else (T('soon') if s == 'soon' else T('past'))

def work(aid, n): return W[aid][n - 1]
def label(aid, n):
    t, med, size, yr = work(aid, n)
    return f"{aname(aid)}, {t}, {yr}, {med}, {size}" if L == 'en' else f"{aname(aid)} 「{t}」 {yr}, {med}, {size}"

def tile(aid, n):
    t, med, size, yr = work(aid, n)
    key = f'{aid}-{n:02d}'; w, h = DIMS[key]; src = f'{P()}img/{key}.jpg'
    caphtml = f'<span class="t"><i>{E(t)}</i>, {yr}</span><br><span class="muted">{E(aname(aid))} · {E(med)} · {E(size)}</span>'
    return (f'<figure class="tile" style="margin:0">'
            f'<button class="sq" type="button" data-set="{aid}" data-src="{src}" data-alt="{E(aname(aid))} — {E(t)}" data-caphtml="{E(caphtml)}" data-work="{E(label(aid, n))}" aria-label="{E(t)}">'
            f'<img src="{src}" width="{w}" height="{h}" alt="{E(aname(aid))} — {E(t)}" loading="lazy"></button>'
            f'<figcaption class="cap"><i>{E(t)}</i> <span class="y">{yr}</span><br><span class="y">{E(med)} · {E(size)}</span></figcaption>'
            f'<button class="ask" type="button" data-ask="{E(label(aid, n))}">{E(T("ask_work"))}</button></figure>')

# 11/16 대표님: 링크 미리보기가 그냥 사진처럼 보임 → 한국어 페이지는 '톡톡!' 버튼 카드(tools/make_og_cards.py)
OG_CARD = {'': 'og-index', 'artists.html': 'og-index', 'exhibitions.html': 'og-index', 'buy.html': 'og-buy',
           'park.html': 'og-park', 'kong.html': 'og-kong', 'yi.html': 'og-yi'}

def head(title, desc, page, cur='', image='img/install-room.jpg', ld=None):
    og_image, og_title, og_w, og_h = image, title, 1200, 630
    if L == 'ko' and page in OG_CARD and os.path.exists(os.path.join(HERE, 'img', 'og', OG_CARD[page] + '.jpg')):
        og_image = f'img/og/{OG_CARD[page]}.jpg?v=1'
        og_title = '👆 톡톡 · ' + title
    else:
        try:
            from PIL import Image as _I
            og_w, og_h = _I.open(os.path.join(HERE, image)).size
        except Exception:
            og_w, og_h = 1200, 630
    nav = list(zip(['artists.html', 'exhibitions.html', 'buy.html', 'visit.html'], T('nav')))
    navh = ''.join(f'<a href="{h}"' + (' aria-current="page"' if cur == h else '') + f'>{E(t)}</a>' for h, t in nav)
    def url(lg): return BASE + ('' if lg == 'ko' else lg + '/') + page
    def rel(lg):
        if lg == L: return page or './'
        if L == 'ko': return f'{lg}/{page}'
        return (f'../{page}' or '../') if lg == 'ko' else f'../{lg}/{page}'
    langs = ''.join(f'<a href="{rel(lg)}" hreflang="{HTML_LANG[lg]}" lang="{HTML_LANG[lg]}"' + (' aria-current="true"' if lg == L else '') + f'>{LANG_LABEL[lg]}</a>' for lg in LANGS)
    alts = ''.join(f'<link rel="alternate" hreflang="{HTML_LANG[lg]}" href="{url(lg)}">' for lg in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{url("ko")}">'
    return f'''<!doctype html>
<html lang="{HTML_LANG[L]}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
{'<meta name="robots" content="noindex">' if NOINDEX else ''}
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url(L)}">{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(T('sub'))}">
<meta property="og:title" content="{E(og_title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{BASE}{og_image}"><meta property="og:image:width" content="{og_w}"><meta property="og:image:height" content="{og_h}"><meta property="og:locale" content="{OG_LOCALE[L]}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{P()}assets/style.css?v={ver('style.css')}">
<link rel="icon" href="{P()}../assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="{P()}../assets/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{P()}../assets/apple-touch-icon.png">
{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ''}
{PIXEL}</head><body>
<header class="top"><div class="wrap">
<a class="logo" href="./"><b><strong>M</strong><i>.</i> GALLERY</b><span>{E(T('sub'))}</span></a>
<nav class="nav" aria-label="menu">{navh}</nav>
</div><div class="langs"><div class="wrap">{langs}</div></div></header>
<main>'''

def foot():
    b = T('bar')
    return f'''</main>
<footer><div class="wrap">
<p><b>{E(T('foot1'))}</b></p>
<p>{E(T('contact'))} +82 1533-8771 · KakaoTalk <a href="{KAKAO}" target="_blank" rel="noopener">신불당M갤러리</a> · {E(T('insta_l'))} <a href="https://www.instagram.com/shinbuldang_artcenter/" target="_blank" rel="noopener">@shinbuldang_artcenter</a> · <a href="{OFFICIAL}" target="_blank" rel="noopener">{E(T('center'))}</a> · <a href="{P()}../">{E(T('arthall'))}</a></p>
<p><a class="btn" href="{KAKAO}/friend" target="_blank" rel="noopener">{E(FRIEND[L])}</a></p>
<p>{E(T('foot_note'))}</p>
</div></footer>
<nav class="bar" aria-label="quick"><button class="main" type="button" data-ask="">{E(b[0])}</button><a href="tel:15338771">{E(b[1])}</a><a href="{NAVER_MAP}" target="_blank" rel="noopener">{E(b[2])}</a></nav>
<script src="{P()}assets/site.js?v={ver('site.js')}" defer></script>
<script src="{P()}../assets/live.js?v=1212b" defer></script>
<script type="text/javascript" src="//wcs.pstatic.net/wcslog.js"></script>
<script type="text/javascript">if(!wcs_add) var wcs_add = {{}};wcs_add["wa"] = "88f1dc14c3c978";if(window.wcs){{wcs_do();}}</script>
</body></html>
'''

def ex_card(x):
    st, w, title, when, where, ids, img, link = x
    reps = [A[i] for i in ids if A[i]['rep']]
    if img:
        ph = f'<div class="ph"><img src="{P()}img/{img}.jpg" alt="{E(ex_title(title))}" loading="lazy"></div>'
    elif reps:
        ph = '<div class="ph art">' + ''.join(f'<img src="{P()}img/{r["id"]}-{r["rep"]:02d}.jpg" alt="{E(aname(r["id"]))}" loading="lazy">' for r in reps[:2]) + '</div>'
    else:
        ph = f'<div class="ph empty">{E(ex_title(title))}</div>'
    href = 'kong.html' if (img and 'kong' in ids) else (OFFICIAL + link if link else None)
    inner = f'{ph}<div class="ex-meta"><span class="st">{E(ex_state(st))}</span><span class="ar">{E(who(w))}</span><span class="ti">{E(ex_title(title))}</span><span class="dt">{E(when)}<br>{E(ex_where(where))}</span></div>'
    if href:
        ext = '' if href.endswith('.html') else ' target="_blank" rel="noopener"'
        return f'<a class="ex-card" href="{href}"{ext}>{inner}</a>'
    return f'<div class="ex-card">{inner}</div>'

def sched_card(x, show='2000-01-01'):
    on = show <= TODAY <= x['end']
    st = T('soon') if TODAY < x['start'] else T('now')
    ph = (f'<div class="ph"><img src="{P()}img/{x["img"]}.jpg" alt="{E(ex_title(x["title"]))}" loading="lazy"></div>' if x['img']
          else f'<div class="ph empty title-card"><span class="tc-k">M GALLERY · 2F</span><b>{E(ex_title(x["title"]))}</b><span class="tc-w">{E(who(x["who"]))}</span><span class="tc-d">{E(x["when"])}</span></div>')
    if x.get('link'): ph = f'<a href="{x["link"]}">{ph}</a>'
    return (f'<div class="ex-card" data-ex-show="{show}" data-ex-start="{x["start"]}" data-ex-end="{x["end"]}"' + ('' if on else ' hidden') + '>'
            f'{ph}<div class="ex-meta"><span class="st" data-ex-state data-now="{E(T("now"))}" data-soon="{E(T("soon"))}">{E(st)}</span><span class="ar">{E(who(x["who"]))}</span>'
            f'<span class="ti">{E(ex_title(x["title"]))}</span><span class="dt">{E(x["when"])}<br>{E(ex_where(x["where"]))}</span>{press_line(x)}{see_works(x)}</div></div>')

def see_works(x):  # 12/29 대표님: 눌러 들어가면 작품이 바로 보이게
    return f'<span><a class="btn line" style="margin-top:8px" href="{x["link"]}">{E(KY.T[L]["see"])} →</a></span>' if x.get('link') else ''
PRESS_L = {'ko': '언론 보도', 'en': 'Press', 'ja': '報道', 'zh': '媒体报道'}
def press_line(x):
    if not x.get('press'): return ''
    links = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{E(ko if L == "ko" else en)}</a>' for ko, en, u in x['press'])
    return f'<span class="press">{E(PRESS_L[L])}: {links}</span>'

def sched_hero(x):
    on = x['show'] <= TODAY <= x['end']
    st = T('soon') if TODAY < x['start'] else T('now')
    pic = (f'<picture><img src="{P()}img/{x["img"]}.jpg" alt="{E(ex_title(x["title"]))}"></picture>' if x['img'] else '')
    return (f'<a class="hero{"" if x["img"] else " noimg"}" href="{x.get("link", "exhibitions.html")}" data-ex-group="hero" data-ex-show="{x["show"]}" data-ex-start="{x["start"]}" data-ex-end="{x["end"]}"' + ('' if on else ' hidden') + '>'
            f'{pic}<div class="over"><div class="wrap"><span class="state" data-ex-state data-now="{E(T("now"))}" data-soon="{E(T("soon"))}">{E(st)}</span>'
            f'<h1>{E(ex_title(x["title"]))}</h1><span class="when">{E(who(x["who"]))} · {E(x["when"])} · {E(ex_where(x["where"]))}</span></div></div></a>')

def name_card(a):
    if a['rep']:
        ph = f'<div class="ph"><img src="{P()}img/{a["id"]}-{a["rep"]:02d}.jpg" alt="{E(aname(a["id"]))}" loading="lazy"></div>'
    elif a.get('pics'):
        ph = f'<div class="ph"><img src="{P()}img/{a["pics"][0]}.jpg" alt="{E(aname(a["id"]))}" loading="lazy"></div>'
    else:
        ph = f'<div class="ph empty">{E(aname(a["id"])[0])}</div>'
    return f'<a class="name-card" href="{a["id"]}.html">{ph}<div><b>{E(aname(a["id"]))}</b><span>{E(asub(a["id"]))}</span></div></a>'

def collect_band():
    return f'''<div class="collect"><div class="wrap">
<div><h2>{E(T('collect_h'))}</h2><p class="muted" style="margin-top:6px">{E(T('collect_p'))}</p></div>
<div class="btns"><a class="btn" href="{KAKAO}/chat" target="_blank" rel="noopener">{E(T('kakao_btn'))}</a><a class="btn line" href="buy.html">{E(T('buy_btn'))}</a></div>
</div></div>'''

def visit_block():
    return f'''<div class="wrap"><section class="visit">
<div><h2 style="font-size:1.45rem;margin-bottom:18px">{E(T('visit'))}</h2>
<dl><dt>{E(T('place'))}</dt><dd>{T('place_v')}</dd>
<dt>{E(T('hours'))}</dt><dd>{E(T('hours_v'))}</dd>
<dt>{E(T('park'))}</dt><dd>{E(T('park_v'))}</dd>
<dt>{E(T('also'))}</dt><dd>{E(T('also_v'))}</dd>
<dt>{E(T('contact'))}</dt><dd>{E(T('contact_v'))}</dd></dl></div>
<div style="display:grid;gap:12px;align-content:end"><p class="muted">{E(T('visit_p'))}</p>
<div class="btns"><a class="btn" href="{NAVER_MAP}" target="_blank" rel="noopener">{E(T('nmap'))}</a><a class="btn line" href="{KAKAO_MAP}" target="_blank" rel="noopener">{E(T('kmap'))}</a></div></div>
</section></div>'''

OUT = HERE
def write(name, s): open(os.path.join(OUT, name), 'w', encoding='utf-8').write(s)

def index():
    ld = {"@context": "https://schema.org", "@type": "ArtGallery", "name": "신불당아트센터 M갤러리", "alternateName": "M Gallery at Shinbuldang Art Center",
          "url": BASE, "telephone": "1533-8771", "isAccessibleForFree": True, "openingHours": "Mo-Su 10:00-20:00",
          "address": {"@type": "PostalAddress", "streetAddress": "불당34길 3-16", "addressLocality": "천안시 서북구", "addressRegion": "충청남도", "addressCountry": "KR"},
          "sameAs": ["https://m.place.naver.com/place/1736034520", KAKAO, "https://www.instagram.com/shinbuldang_artcenter/", ARTSY_GAL],
          "event": [{"@type": "ExhibitionEvent", "name": f"{who(x['who'])} 「{x['title']}」", "startDate": x['start'], "endDate": x['end'],
                     "eventStatus": "https://schema.org/EventScheduled", "location": {"@type": "ArtGallery", "name": "신불당아트센터 M갤러리", "address": "충청남도 천안시 서북구 불당34길 3-16 2층"}}
                    for x in SCHEDULE if x['end'] >= TODAY]}
    ans = ''
    if L == 'ko':  # 손님 질문 바로 답 칸(12/29, shinbuldang-aeo 스킬). 화면 글과 이름표가 같아야 한다
        soon = [x for x in SCHEDULE if x['end'] >= TODAY]
        qa = [('천안에서 무료로 볼 수 있는 갤러리가 있나요?', '신불당아트센터 M갤러리입니다. 천안시 서북구 불당34길 3-16 신불당아트센터 2층에 있고, 매일 오전 10시부터 오후 8시까지 무료로 볼 수 있습니다. 지하주차장은 2시간 무료입니다.')]
        qa.append(('1층에 공연이나 행사가 있는 날에도 전시를 볼 수 있나요?', '네. 1층에 공연이나 대관 행사가 있는 날에도 2층 전시는 같은 시간에 보실 수 있습니다. 못 들어가시는 날이 생기면 이 홈페이지에 미리 적어 두겠습니다.'))  # 12/31 대표님 '가'(작업표 290)
        for x in soon:
            if x.get('link'):
                qa.append((f"{who(x['who'])} 전시는 어디서, 언제까지 하나요?", f"{who(x['who'])}의 「{x['title']}」은 {KDATE(x['start'])}부터 {KDATE(x['end'])}까지 M갤러리·VIP갤러리에서 열리는 초대전입니다. M갤러리는 천안시 서북구 불당34길 3-16 신불당아트센터 2층에 있습니다. 매일 오전 10시부터 오후 8시까지 무료로 관람할 수 있고, 지하주차장은 2시간 무료입니다." + (f" 오프닝은 {x['opening']}입니다." if x.get('opening') else '') + " 작품 문의는 1533-8771이나 카카오톡 채널 신불당M갤러리로 해 주세요."))
        if soon: qa.append(('지금과 다음 전시는 무엇인가요?' if any(TODAY < x['start'] for x in soon) else '지금 하는 전시는 무엇인가요?', ' '.join(f"{who(x['who'])} 「{x['title']}」 {x['when']}, 신불당아트센터 {x.get('place', '2층 M갤러리')}." for x in soon) + ' 무료로 관람할 수 있고, 매일 오전 10시부터 오후 8시(10:00–20:00)까지 엽니다.'))
        qa += [('작품을 살 수 있나요?', '네. 전시 작품과 전속 작가 작품을 구매하실 수 있습니다. 전화 1533-8771이나 카카오톡 채널 신불당M갤러리로 물어봐 주세요.'),
               ('갤러리 대관도 되나요?', '네. M갤러리 전관은 하루 19만 원이고 7일 이상부터 대관합니다(부가세 별도). 날짜는 1533-8771로 문의해 주세요.')]
        ld = {"@context": "https://schema.org", "@graph": [{k: v for k, v in ld.items() if k != '@context'}, {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]}
        ans = '<section class="block" id="qa"><h2>자주 묻는 질문</h2>' + ''.join(f'<h3 style="margin:18px 0 4px;font-size:1.05rem;word-break:keep-all">{E(q)}</h3><p class="muted" style="word-break:keep-all">{E(a)}</p>' for q, a in qa) + '<p class="faint" style="margin-top:14px">2027년 1월 1일 기준</p></section>'
    s = head(T('t_home'), T('d_home'), '', ld=ld)
    any_on = any(x['show'] <= TODAY <= x['end'] for x in SCHEDULE)
    s += ''.join(sched_hero(x) for x in sorted(LIVE(), key=lambda x: not x.get('link')))  # 작품 페이지가 있는 초대전을 맨 위로
    s += (f'<a class="hero noimg" href="exhibitions.html" data-ex-fallback="hero"' + (' hidden' if any_on else '') + f'><div class="over"><div class="wrap"><span class="state">M GALLERY</span><h1>{E(T("t_exh"))}</h1><span class="when">{E(T("hours_v"))}</span></div></div></a>')
    s += f'''<div class="wrap">
{ans}
<section class="block"><h2>{E(T('exh'))} <a class="more" href="exhibitions.html">{E(T('more'))}</a></h2>
<div class="ex-grid">{''.join(sched_card(x) for x in LIVE())}</div></section>
<section class="block"><h2>{E(T('artists'))} <a class="more" href="artists.html">{E(T('more'))}</a></h2>
<div class="names">{''.join(name_card(a) for a in ARTISTS)}</div></section>
<section class="block"><h2>{E(T('scene'))} <a class="more" href="https://www.instagram.com/shinbuldang_artcenter/" target="_blank" rel="noopener">{E(T('insta'))}</a></h2>
<div class="strip">{''.join(f'<a href="https://www.instagram.com/shinbuldang_artcenter/" target="_blank" rel="noopener"><img src="{P()}img/{k}.jpg" alt="{E(T("scene"))}" loading="lazy"></a>' for k in STRIP)}</div></section>
</div>
{collect_band()}
{visit_block()}'''
    write('index.html', s + foot())

def artists_page():
    s = head(f"{T('t_artists')} | {T('t_suffix')}", T('d_artists'), 'artists.html', cur='artists.html')
    s += f'<div class="wrap a-head"><h1>{E(T('t_artists'))}</h1></div>'
    s += f'<div class="wrap"><section class="block"><h2>{E(T("exclusive"))}</h2><div class="names">{"".join(name_card(a) for a in ARTISTS)}</div></section></div>'
    write('artists.html', s + collect_band() + foot())

def exhibitions_pages():
    cur = [x for x in EXHIBITIONS if x[0] != 'past']; past = [x for x in EXHIBITIONS if x[0] == 'past']
    def tabs(c):
        return (f'<nav class="tabs"><a href="exhibitions.html"' + (' aria-current="page"' if c == 1 else '') + f'>{E(T("tab_now"))}</a>'
                f'<a href="exhibitions-past.html"' + (' aria-current="page"' if c == 2 else '') + f'>{E(T("tab_past"))}</a></nav>')
    s = head(f"{T('t_exh')} | {T('t_suffix')}", T('d_exh'), 'exhibitions.html', cur='exhibitions.html')
    s += f'<div class="wrap a-head"><h1>{E(T('t_exh'))}</h1></div>'
    s += f'<div class="wrap">{tabs(1)}<div class="ex-grid">{"".join(sched_card(x) for x in LIVE())}{"".join(ex_card(x) for x in cur)}</div></div>'
    write('exhibitions.html', s + foot())
    s = head(f"{T('t_past')} | {T('t_suffix')}", T('d_past'), 'exhibitions-past.html', cur='exhibitions.html')
    srows = ''.join(f'<li data-ex-show="{_next_day(x["end"])}" data-ex-end="9999-12-31"' + ('' if TODAY > x['end'] else ' hidden') + f'><time>{E(x["when"])}</time><span>{E(who(x["who"]))} · {E(ex_title(x["title"]))} <span class="faint">{E(ex_where(x["where"]))}</span></span></li>' for x in reversed(SCHEDULE))
    rows = srows + ''.join(f'<li><time>{E(x[3])}</time><span>' + (f'<a href="{OFFICIAL}{x[7]}" target="_blank" rel="noopener">' if x[7] else '') + f'{E(who(x[1]))} · {E(ex_title(x[2]))}' + ('</a>' if x[7] else '') + f' <span class="faint">{E(ex_where(x[4]))}</span></span></li>' for x in past)
    s += f'<div class="wrap a-head"><h1>{E(T('t_past'))}</h1></div>'
    s += f'<div class="wrap">{tabs(2)}<ul class="list">{rows}</ul><p class="faint" style="margin-top:14px"><a href="{OFFICIAL}galleryPast" target="_blank" rel="noopener">{E(T("all_past"))}</a></p></div>'
    write('exhibitions-past.html', s + foot())

from PIL import Image as _I2
def artist_page(a):
    aid = a['id']; works = W.get(aid, [])
    nm = aname(aid)
    ld = {"@context": "https://schema.org", "@type": "Person", "name": nm, "affiliation": {"@type": "ArtGallery", "name": "M Gallery, Shinbuldang Art Center"}}
    title = f"{nm} | {T('t_artist_suffix')}"
    desc = f"{T('t_artist_suffix')} {nm}. {afield(aid)}."
    _i = aintro(aid).strip()
    if _i: desc = (desc + ' ' + _i)[:150].rstrip() + ('…' if len(desc + ' ' + _i) > 150 else '')
    img = f'img/{aid}-{a["rep"]:02d}.jpg' if a['rep'] else (f'img/{a["pics"][0]}.jpg' if a.get('pics') else 'img/install-room.jpg')
    s = head(title, desc, f'{aid}.html', cur='artists.html', image=img, ld=ld)
    mine = [x for x in EXHIBITIONS if aid in x[5]]
    sub = [('#about', T('about'))] + ([('#works', f"{T('works')} {len(works)}")] if works else []) + ([('#exhibitions', T('exh'))] if mine else []) + [('#cv', T('cv'))]
    second = a['en'].upper() if L == 'ko' else A[aid]['ko']
    s += f'<div class="wrap a-head"><h1>{E(nm)}<span>{E(second)}</span></h1></div>'
    s += '<nav class="subnav"><div class="wrap">' + ''.join(f'<a href="{h}">{E(t)}</a>' for h, t in sub) + '</div></nav><div class="wrap">'
    if a['rep']:
        key = f'{aid}-{a["rep"]:02d}'; w, h = DIMS[key]
        s += f'<div class="feature"><img src="{P()}img/{key}.jpg" width="{w}" height="{h}" alt="{E(nm)} — {E(work(aid, a["rep"])[0])}"></div>'
    side = f'<p class="faint">{E(afield(aid))}</p>'
    if a['insta']: side += f'<p class="faint">{E(T("insta_l"))} <a href="https://www.instagram.com/{a["insta"]}/" target="_blank" rel="noopener">@{a["insta"]}</a></p>'
    side += f'<div class="btns" style="margin-top:6px"><button class="btn" type="button" data-ask="{E(nm)}">{E(T("ask_artist"))}</button></div>'
    if L != 'ko' and aid in ARTSY:
        side += f'<p style="margin-top:10px"><a class="btn line" href="{ARTSY[aid]}" target="_blank" rel="noopener">{E(ARTSY_T[L])} ↗</a></p>'
    second_intro = f'<p class="en">{E(ARTIST_T[aid]["en"][2])}</p>' if L == 'ko' else ''
    s += f'<section class="about" id="about" style="scroll-margin-top:140px"><div style="display:grid;gap:14px"><p>{E(aintro(aid))}</p>{second_intro}</div><div class="side">{side}</div></section>'
    if L == 'ko' and aid in VIDEO:
        v = VIDEO[aid]
        s += f'<section class="block" id="video"><h2>{E(v[2])}</h2><video controls preload="none" playsinline poster="video/{v[1]}" style="width:100%;height:auto;aspect-ratio:16/9;background:#111;border-radius:6px"><source src="video/{v[0]}" type="video/mp4"></video></section>'
    if works:
        s += f'<section class="block" id="works" style="scroll-margin-top:140px"><div class="viewbar"><h2>{E(T("works"))}</h2><span class="faint">{E(T("tap"))}</span></div><div class="tiles">'
        s += ''.join(tile(aid, i + 1) for i in range(len(works))) + '</div></section>'
    else:
        if a.get('pics'):
            from PIL import Image as _I
            def _wh(k): return _I.open(os.path.join(HERE, 'img', k + '.jpg')).size
            _cap = f'{E(nm)} · {E(ex_title("身體視詩"))} 2025'
            s += f'<section class="block" id="works" style="scroll-margin-top:140px"><div class="viewbar"><h2>{E(T("works"))}</h2><span class="faint">{E(T("tap"))}</span></div><div class="tiles">' + ''.join(f'<figure class="tile" style="margin:0"><button class="sq" type="button" data-set="{aid}" data-src="{P()}img/{k}.jpg" data-alt="{_cap}" data-caphtml="{E(_cap)}" data-work="{_cap}" aria-label="{_cap}"><img src="{P()}img/{k}.jpg" width="{_wh(k)[0]}" height="{_wh(k)[1]}" alt="{_cap}" loading="lazy"></button><figcaption class="cap">{_cap}</figcaption></figure>' for k in a['pics'] if 'show' not in k) + '</div></section>'
        if not a.get('pics'):
            s += f'<section class="block"><p class="muted">{E(T("preparing"))}</p></section>'
    if mine:
        rows = ''.join(f'<li><time>{E(x[3])}</time><span>' + (f'<a href="{OFFICIAL}{x[7]}" target="_blank" rel="noopener">' if x[7] else '') + f'{E(ex_title(x[2]))}' + ('</a>' if x[7] else '') + f' <span class="faint">{E(ex_where(x[4]))}</span></span></li>' for x in mine)
        s += f'<section class="block" id="exhibitions" style="scroll-margin-top:140px"><h2>{E(T("mg_exh"))}</h2><ul class="list">{rows}</ul>' + ''.join(f'<img src="{P()}img/{k}.jpg" width="{_I2.open(os.path.join(HERE, "img", k + ".jpg")).size[0]}" height="{_I2.open(os.path.join(HERE, "img", k + ".jpg")).size[1]}" alt="{E(nm)} · {E(ex_title("身體視詩"))} 2025 poster" loading="lazy" style="display:block;width:min(360px,100%);height:auto;margin-top:16px;box-shadow:0 8px 20px -12px rgba(0,0,0,.4)">' for k in a.get('pics', []) if 'show' in k) + '</section>'
    def ul(items, cut=5):
        if len(items) > cut:
            return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items[:cut]) + '</ul><details><summary>+</summary><ul>' + ''.join(f'<li>{E(x)}</li>' for x in items[cut:]) + '</ul></details>'
        return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'
    cv = a['cv'] if L == 'ko' else CV_EN[aid]
    s += f'<section class="block" id="cv" style="scroll-margin-top:140px"><h2>{E(T("cv"))}</h2><div class="cv">' + ''.join(f'<div><h3>{E(k if L == "ko" else CV_HEAD[k][L])}</h3>{ul(v)}</div>' for k, v in cv.items()) + '</div></section>'
    s += f'<section class="block"><h2>{E(T("others"))}</h2><div class="names">{"".join(name_card(o) for o in ARTISTS if o["id"] != aid)}</div></section></div>'
    write(f'{aid}.html', s + collect_band() + foot())

def zeron_page():
    t = KY.T[L]; n_all = len(KY.JARS) + len(KY.LAND) + len(KY.FIG)
    ld = {"@context": "https://schema.org", "@type": "ExhibitionEvent", "name": f"ZERON KIM(김영환) 「환상적 리얼리즘 展」", "startDate": "2026-12-30", "endDate": KY.END, "isAccessibleForFree": True,
          "performer": {"@type": "Person", "name": "김영환", "alternateName": "ZERON KIM"}, "image": BASE + "img/zeron-05.jpg",
          "location": {"@type": "ArtGallery", "name": "신불당아트센터 M갤러리", "address": "충청남도 천안시 서북구 불당34길 3-16 2층"}}
    s = head(t['title'], t['desc'], KY.PAGE, cur='exhibitions.html', image='img/zeron-05.jpg', ld=ld)
    s += f'<div class="wrap a-head"><h1>{E(t["name"])}<span>{E(t["second"])}</span></h1><p style="margin-top:10px">{E(t["when"])}</p><p class="faint">{E(t["visit"])}</p><p class="faint" data-ex-show="2026-12-01" data-ex-end="2027-01-04"' + ('' if TODAY <= '2027-01-04' else ' hidden') + f'>{E(t["open"])}</p></div>'
    groups = [('jar', KY.JARS), ('land', KY.LAND), ('fig', KY.FIG)]
    s += '<nav class="subnav"><div class="wrap">' + ''.join(f'<a href="#{k}">{E(t[k].split(" · ")[0])} {len(w)}</a>' for k, w in groups) + f'<a href="#about">{E(T("about"))}</a></div></nav><div class="wrap">'
    def zt(w):
        no, ko, en, yr, med, size = w; ti = ko if L == 'ko' else en; m = med[0] if L == 'ko' else med[1]
        src = f'{P()}img/zeron-{no:02d}.jpg'; iw, ih = _I2.open(os.path.join(HERE, 'img', f'zeron-{no:02d}.jpg')).size
        info = ' · '.join(x for x in (m, size) if x); lab = f'{t["name"]} 「{ti}」 {yr}, {info}' if L != 'en' else f'{t["name"]}, {ti}, {yr}, {info}'
        cap = f'<span class="t"><i>{E(ti)}</i>, {yr}</span><br><span class="muted">{E(t["name"])} · {E(info)}</span>'
        return (f'<figure class="tile" style="margin:0"><button class="sq" type="button" data-set="zeron" data-src="{src}" data-alt="{E(lab)}" data-caphtml="{E(cap)}" data-work="{E(lab)}" aria-label="{E(ti)}">'
                f'<img src="{src}" width="{iw}" height="{ih}" alt="{E(lab)}" loading="lazy"></button><figcaption class="cap"><i>{E(ti)}</i> <span class="y">{yr}</span><br><span class="y">{E(info)}</span></figcaption>'
                f'<button class="ask" type="button" data-ask="{E(lab)}">{E(T("ask_work"))}</button></figure>')
    # 대표작 = 달항아리·풍경 → 달항아리 8점 다음에 바로 풍경, 나머지 달항아리는 그 뒤
    secs = [('jar', KY.JARS[:8], t['jar']), ('land', KY.LAND, t['land']), ('jar2', KY.JARS[8:], t['jar_more']), ('fig', KY.FIG, t['fig'])]
    for i, (k, w, hd) in enumerate(secs):
        s += f'<section class="block" id="{k}" style="scroll-margin-top:140px"><div class="viewbar"><h2>{E(hd)}</h2>' + (f'<span class="faint">{E(T("tap"))}</span>' if i == 0 else '') + '</div><div class="tiles">' + ''.join(zt(x) for x in w) + '</div></section>'
    # 12/30 드라이브 '전시 사진'(직원 촬영) 중 사람 없는 전경 4장 — 작품 사진이라 보정 없이 원본
    s += f'<section class="block" id="view"><h2>{E(T("scene"))}</h2><div class="strip">' + ''.join(f'<a href="{P()}img/zeron-view-{i}.jpg" target="_blank" rel="noopener"><img src="{P()}img/zeron-view-{i}.jpg" alt="{E(t["name"])} · {E(T("scene"))}" loading="lazy"></a>' for i in range(1, 5)) + '</div></section>'
    x = next(x for x in SCHEDULE if x.get('link') == KY.PAGE)
    s += f'<p class="faint">{E(t["note"])}</p>'
    s += f'<section class="about" id="about" style="scroll-margin-top:140px"><div style="display:grid;gap:14px">' + ''.join(f'<p>{E(q)}</p>' for q in t['intro']) + f'</div><div class="side">{press_line(x)}<div class="btns"><button class="btn" type="button" data-ask="{E(t["name"])}">{E(T("ask_artist"))}</button><a class="btn line" href="visit.html">{E(t["how"])}</a></div></div></section></div>'
    write(KY.PAGE, s + collect_band() + foot())

def buy_page():
    s = head(f"{T('t_buy')} | {T('t_suffix')}", T('d_buy'), 'buy.html', cur='buy.html')
    steps = ''.join(f'<li><time>{E(a)}</time><span>{E(b)}</span></li>' for a, b in T('steps'))
    s += f'<div class="wrap a-head"><h1>{E(T('t_buy'))}</h1></div>'
    s += f'''<div class="wrap">{CALM_KO if L == 'ko' else ''}<section class="block"><h2>{E(T('buy_h'))}</h2>
<div class="about" style="padding-top:0"><div style="display:grid;gap:16px"><p>{E(T('buy_p'))}</p><ul class="list">{steps}</ul></div>
<div class="side"><p><b>{E(T('rec_h'))}</b></p><p class="muted">{E(T('rec_p'))}</p>
<div class="btns" style="margin-top:6px"><a class="btn" href="{KAKAO}/chat" target="_blank" rel="noopener">{E(T('rec_btn'))}</a><button class="btn line" type="button" data-ask="">{E(T('other_btn'))}</button></div>
</div></div></section>
{GIFT_KO if L == 'ko' else ''}
<section class="block"><h2>{E(T('by_artist'))}</h2><div class="names">{''.join(name_card(a) for a in ARTISTS)}</div></section></div>'''
    write('buy.html', s + foot())

# 12/16 이상한마케팅 진단 TOP10 8번: "살 것 같은 부담·카톡 어색함" 걱정에 미리 적어 둔 흐름으로 답함 (관람 시간은 hours_v와 같게)
CALM_KO = f'''<section class="block" id="calm"><h2>관람만 하셔도 됩니다</h2>
<div class="about" style="padding-top:0"><div style="display:grid;gap:14px">
<p>그림을 잘 몰라도, 살 생각이 없어도 괜찮아요. 천천히 보고 가세요. 마음에 드는 작품이 생기면 그때 물어보셔도 됩니다.</p>
<ul class="list">
<li><time>관람</time><span>무료</span></li>
<li><time>운영시간</time><span>매일 10:00–20:00</span></li>
<li><time>주차</time><span>건물 지하주차장 2시간 무료</span></li>
<li><time>장소</time><span>신불당아트센터 2층 · 1층은 멜버른커피하우스</span></li>
</ul>
</div>
<div class="side"><p><b>카톡으로는 이렇게 보내 주세요</b></p>
<p class="muted">세 가지만 있으면 어울리는 작품을 추려 드려요.</p>
<ul class="list">
<li><time>① 공간 사진</time><span>걸 곳 사진 한 장 (거실 벽, 가게 카운터 뒤, 병원 대기실 등)</span></li>
<li><time>② 예산</time><span>생각하신 대략의 금액대</span></li>
<li><time>③ 분위기</time><span>밝은 색, 차분한 추상화, 꽃 그림처럼 한마디</span></li>
</ul>
<p class="muted" style="border-left:3px solid var(--line);padding-left:12px">예: "거실 소파 위 벽이에요. 폭은 2m쯤이고, 예산은 ○○만 원 안팎이에요. 밝고 따뜻한 느낌이면 좋겠어요."</p>
<div class="btns" style="margin-top:6px"><a class="btn" href="{KAKAO}/chat" target="_blank" rel="noopener">카톡으로 보내기</a></div>
</div></div></section>'''

GIFT_KO = '''<section class="block" id="gift"><h2>개업·이사 선물로 그림 고르기</h2>
<div class="about" style="padding-top:0"><div style="display:grid;gap:14px">
<p>꽃이나 화분은 시들지만 그림은 오래 남아요. 개업한 가게, 새로 문을 연 병원·사무실, 이사한 집에 걸 그림을 M갤러리 작가 작품 중에서 골라 드려요.</p>
<ul class="list">
<li><time>개업 선물</time><span>카페·식당·가게 벽에 어울리는 밝은 색 작품</span></li>
<li><time>개원 선물</time><span>병원·사무실 대기실처럼 오래 머무는 곳에 편안한 작품</span></li>
<li><time>집들이</time><span>거실·현관 크기에 맞춘 작품</span></li>
</ul>
<p class="muted">걸 곳 사진 한 장, 벽 크기, 예산을 카톡으로 보내 주시면 어울리는 작품을 추려 드려요. 가격은 작품마다 달라 문의로 안내해 드려요.</p>
</div>
<div class="side"><p><b>직접 보고 고르기</b></p><p class="muted">2층 M갤러리는 무료로 매일 10:00–20:00 열려 있어요. 1층 멜버른커피하우스에서 커피 한 잔 하며 천천히 고르셔도 좋아요. 건물 지하주차장 2시간 무료.</p></div>
</div></section>'''

def visit_page():
    s = head(f"{T('t_visit')} | {T('t_suffix')}", T('d_visit'), 'visit.html', cur='visit.html', image='img/install-wide.jpg')
    s += f'<div class="wrap a-head"><h1>{E(T('t_visit'))}</h1></div>'
    s += f'<div class="wrap" style="padding-top:24px"><img src="{P()}img/install-wide.jpg" alt="{E(T("sub"))}" style="width:100%"></div>'
    write('visit.html', s + visit_block() + foot())

PAGES = ['', 'artists.html', 'exhibitions.html', 'exhibitions-past.html', 'buy.html', 'visit.html', KY.PAGE] + [f'{a["id"]}.html' for a in ARTISTS]

def sitemap():
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for lg in LANGS:
        for p in PAGES: x += f'<url><loc>{BASE}{"" if lg == "ko" else lg + "/"}{p}</loc></url>\n'
    open(os.path.join(HERE, 'sitemap.xml'), 'w', encoding='utf-8').write(x + '</urlset>\n')

def build_lang(lg):
    global L, OUT
    L = lg
    OUT = HERE if lg == 'ko' else os.path.join(HERE, lg)
    os.makedirs(OUT, exist_ok=True)
    index(); artists_page(); exhibitions_pages(); buy_page(); visit_page(); zeron_page()
    for a in ARTISTS: artist_page(a)

if __name__ == '__main__':
    for lg in LANGS: build_lang(lg)
    sitemap()
    print('ok', {lg: len([f for f in os.listdir(HERE if lg == 'ko' else os.path.join(HERE, lg)) if f.endswith('.html')]) for lg in LANGS})
