# -*- coding: utf-8 -*-
"""김영환(ZERON KIM) 초대전 작품 페이지 자료 — 12/29 대표님이 드라이브에 올린 '출품작 리스트'(39번까지) 기준.
대표작 = 달항아리·풍경(12/29 대표님) → 이 순서로 앞에, 인물화는 맨 뒤 4점.
뺀 것: 32번 히말라야의 달 25-M4(목록 사진이 다른 작품 25-M2와 같아 확인 전), 37 Donald Trump(정치 인물), 38·39 누드 → 전시장에는 걸림."""
PAGE = 'zeron-kim.html'
END = '2027-01-29'
# (목록 번호, 한글 제목, 영문 제목, 연도, 재료 ko/en, 크기 세로×가로)
C, B = ('캔버스에 유채', 'Oil on canvas'), ('나무판에 유채', 'Oil on woodboard')
def J(no, code, y, size): return (no, f'달항아리 {code}', f'Moon Jar {code}', y, C, size)
JARS = [
  (5, '달.달항아리 26-1', 'Moon · Moon Jar 26-1', 2026, C, '162.2×130.3cm'),  # 목록의 1162.2는 오타, 12/29 대표님 확인
  J(1, '24-S3', 2024, '138×130.3cm'), J(3, '26-S1', 2026, '138×130.3cm'), J(2, '24-S4', 2024, '138×130.3cm'),
  J(4, '25-S1', 2025, '97×91cm'), J(6, '24-S6', 2024, '97×91cm'), J(7, '26-S2', 2026, '97×91cm'), J(18, '26-S8', 2026, '97×91cm'), J(19, '25-S5', 2025, '97×91cm'),
  (20, '청화백자운룡문호 24-5', 'Blue-and-White Porcelain Jar with Cloud and Dragon Design 24-5', 2024, C, '90.9×72.7cm'),
  J(8, '25-S2', 2025, '82×72.7cm'), J(10, '26-S4', 2026, '82×72.7cm'), J(21, '25-S3', 2025, '82×72.7cm'), J(22, '24-S8', 2024, '82×72.7cm'),
  J(9, '26-S3', 2026, '77×72.7cm'), J(17, '24-S1', 2024, '77×72.7cm'), J(15, '24-S9', 2024, '65.1×65.1cm'), J(16, '24-S10', 2024, '65.1×65.1cm'),
  J(11, '24-S13', 2024, '45.5×45.5cm'), J(12, '26-S5', 2026, '45.5×45.5cm'), J(13, '26-S6', 2026, '45.5×45.5cm'), J(14, '26-S7', 2026, '45.5×45.5cm'),
]
LAND = [
  (26, '알프스의 달 2018-3', 'The Moon in the Alps 2018-3', 2018, C, '112.1×162.2cm'), (23, '알프스의 달 25-N1', 'The Moon in the Alps 25-N1', 2025, C, '80×180cm'),
  (29, '알프스의 달 24-M1', 'The Moon in the Alps 24-M1', 2024, C, '112.1×162.2cm'), (24, '에베레스트의 달 26-N2', 'The Moon over Everest 26-N2', 2026, C, '80×180cm'),
  (25, '알프스의 달', 'The Moon in the Alps', 2019, C, '80×180cm'), (28, '에베레스트의 달 26-N3', 'The Moon over Everest 26-N3', 2026, C, '80.3×116.8cm'),
  (27, '알프스의 달 2018-4', 'The Moon in the Alps 2018-4', 2018, C, '91×116.8cm'), (30, '히말라야의 달 26-s1', 'The Moon in the Himalayas 26-s1', 2026, C, '53×72.7cm'),
  (31, '알프스의 달 26-s2', 'The Moon in the Alps 26-s2', 2026, C, '50×72.7cm'),
]
FIG = [
  (33, '소녀의 기도', "A Girl's Prayer", 2010, B, '60.6×90.9cm'), (36, '이중주', 'Duet', 2010, B, '97×162.2cm'),
  (35, '사계', 'Four Seasons', 2010, B, '30×30cm × 4'), (34, '회상 아! 아담', 'Reminiscence – Ah! Adam', 2005, B, '91×116.8cm'),
]
T = {
 'ko': dict(name='김영환', second='ZERON KIM', title='김영환(ZERON KIM) 작품 | 신불당아트센터 M갤러리', desc='김영환 초대전 「환상적 리얼리즘 展」 작품 모아보기. 달항아리와 알프스·히말라야의 달. 2026.12.30~2027.1.29, 신불당아트센터 M갤러리, 관람 무료.',
   jar='달항아리', jar_more='달항아리 더 보기', land='풍경 · 알프스와 히말라야의 달', fig='인물화', see='작품 보기',
   when='「환상적 리얼리즘 展」 · 2026. 12. 30 – 2027. 1. 29', open='오프닝 2027년 1월 4일(월) 오후 2시', visit='2층 M갤러리·VIP갤러리 · 매일 10:00–20:00 · 무료 관람',
   intro=['오스트리아 국립 안게반테미술대학교 회화과와 대학원을 졸업했어요. 빈 환상파 볼프강 후터 교수에게 그림을 배웠어요.', '달항아리와, 달이 뜬 알프스·히말라야 풍경이 이번 전시의 중심이에요. 달항아리는 투명한 물감을 여러 번 겹치고 아주 작은 점을 찍어 그려요.'],
   note='전시 작품 가운데 일부예요. 화면 색은 실제 그림과 조금 다를 수 있어요.', how='오시는 길'),
 'en': dict(name='ZERON KIM', second='김영환', title='ZERON KIM – Works | M Gallery, Shinbuldang Art Center', desc='Works by ZERON KIM (Kim Young-Hwan): moon jars and moonlit Alpine and Himalayan landscapes. Fantastic Realism, 30 Dec 2026 – 29 Jan 2027, M Gallery, Cheonan. Free admission.',
   jar='Moon Jars', jar_more='More Moon Jars', land='Landscapes · The Moon over the Alps and the Himalayas', fig='Figures', see='View works',
   when='Fantastic Realism · 30 Dec 2026 – 29 Jan 2027', open='Opening Mon 4 Jan 2027, 2 pm', visit='2F M Gallery & VIP Gallery · Daily 10:00–20:00 · Free',
   intro=['ZERON KIM (Kim Young-Hwan) studied painting at the University of Applied Arts Vienna, completing its graduate program, under Professor Wolfgang Hutter of the Vienna School of Fantastic Realism.', 'Moon jars and moonlit Alpine and Himalayan landscapes are at the heart of this exhibition. The jars are built up with transparent glazes and countless tiny dots.'],
   note='A selection of the works on view. Colors on screen may differ slightly from the originals.', how='Visit'),
 'ja': dict(name='ZERON KIM', second='김영환', title='ZERON KIM（キム・ヨンファン）作品 | シンブルダン・アートセンター Mギャラリー', desc='ZERON KIM（キム・ヨンファン）招待展「幻想的リアリズム展」の作品。タルハンアリ（月壺）とアルプス・ヒマラヤの月。2026.12.30～2027.1.29、入場無料。',
   jar='月壺（タルハンアリ）', jar_more='月壺をもっと見る', land='風景 · アルプスとヒマラヤの月', fig='人物画', see='作品を見る',
   when='幻想的リアリズム展 · 2026. 12. 30 – 2027. 1. 29', open='オープニング 2027/1/4（月）14:00', visit='2階 Mギャラリー・VIPギャラリー · 毎日 10:00–20:00 · 入場無料',
   intro=['ウィーン応用美術大学の絵画科と大学院を卒業。ウィーン幻想派のヴォルフガング・フッター教授に師事しました。', '月壺と、月の昇るアルプス・ヒマラヤの風景が今回の展覧会の中心です。月壺は透明な絵具を何度も重ね、ごく小さな点を打って描かれています。'],
   note='展示作品の一部です。画面の色は実物と少し異なる場合があります。', how='アクセス'),
 'zh': dict(name='ZERON KIM', second='김영환', title='ZERON KIM 作品 | Shinbuldang艺术中心 M画廊', desc='ZERON KIM 邀请展「幻想现实主义展」作品：月亮罐与阿尔卑斯、喜马拉雅之月。2026.12.30–2027.1.29，免费参观。',
   jar='月亮罐（白瓷大壶）', jar_more='更多月亮罐', land='风景 · 阿尔卑斯与喜马拉雅之月', fig='人物画', see='查看作品',
   when='幻想现实主义展 · 2026. 12. 30 – 2027. 1. 29', open='开幕 2027/1/4（周一）14:00', visit='2楼 M画廊·VIP画廊 · 每天 10:00–20:00 · 免费',
   intro=['毕业于维也纳应用艺术大学绘画系及研究生院，师从维也纳幻想派沃尔夫冈·胡特教授。', '月亮罐，以及明月升起的阿尔卑斯与喜马拉雅风景，是本次展览的中心。月亮罐以多层透明颜料叠加，再点上无数细小的点绘成。'],
   note='此处为部分展出作品。屏幕颜色可能与原作略有差异。', how='交通指南'),
}
