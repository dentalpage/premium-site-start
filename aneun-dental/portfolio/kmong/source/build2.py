# v2: detail images organised around the six planning points of the concept.
import os
from build import BASE, D
OUT = os.path.join(D, 'v2')
os.makedirs(os.path.join(OUT, 'out'), exist_ok=True)
C = 'file://' + D + '/crops/'
C2 = 'file://' + D + '/crops2/'

CSS = """
.point{padding:0 70px 110px}
.p-head{display:grid;grid-template-columns:120px 1fr;column-gap:10px;align-items:start;padding:0 10px 40px}
.p-num{font:500 88px/0.9 'Noto Serif KR',serif;color:var(--accent);letter-spacing:-3px}
.p-kicker{font:700 15px/1 'Pretendard Variable';letter-spacing:3px;color:var(--accent)}
.p-head h3{font:500 44px/1.35 'Noto Serif KR',serif;letter-spacing:-1.4px;margin-top:14px}
.p-head p{font-size:21px;line-height:1.75;color:var(--muted);margin-top:16px}
.shot{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 24px 60px #1b304822;border:1px solid #e3e8ee}
.shot .bar{height:34px;background:#eef1f5;display:flex;align-items:center;gap:7px;padding:0 16px}
.shot .bar i{width:11px;height:11px;border-radius:50%;background:#cfd6de}
.shot img{display:block;width:100%}
.shot+.shot{margin-top:24px}
.cap{margin-top:16px;text-align:center;font-size:16px;color:#8a95a3}
.divider{height:1px;background:var(--line);margin:0 80px 110px}
"""

def page(name, w, body, css=''):
    open(os.path.join(OUT, name + '.html'), 'w').write(BASE % {'w': w, 'body': body, 'css': CSS + css})

def shot(img, cap=''):
    c = f'<p class="cap">{cap}</p>' if cap else ''
    return f'<div class="shot"><div class="bar"><i></i><i></i><i></i></div><img src="{img}"></div>{c}'

def point(n, kicker, title, desc, shots):
    return f"""<div class="point"><div class="p-head"><span class="p-num">{n}</span><div>
<div class="p-kicker">{kicker}</div><h3>{title}</h3><p>{desc}</p></div></div>{shots}</div>"""

POINTS = [
    ('01', '치과만의 콘셉트', '첫 화면부터 병원 고유의 진료 방향과 특별함을 전달합니다.'),
    ('02', '증상 중심 진료 안내', "'잇몸이 부었어요'처럼 환자의 고민에서 출발해 원장님만의 진료 방식과 연결합니다."),
    ('03', '첫 방문 안내', "'먼저 듣고 → 검사하고 → 충분히 설명하는' 과정을 보여줘 방문 전 친숙함을 높입니다."),
    ('04', '스케일링 차별화', '병원만의 관리 시스템과 장점을 소개해 첫 방문을 유도합니다.'),
    ('05', '통증저감 안내', '환자의 두려움을 줄이는 구체적인 배려와 준비 과정을 보여줍니다.'),
    ('06', '대표 진료 강조', '가장 자신 있는 진료의 전문성과 강점을 별도 섹션에서 강조합니다.'),
]

# ---------- 대표이미지 (콘셉트 문구 버전)
page('thumb', 1200, f"""
<div class="t">
  <div class="t-copy">
    <div class="t-tag">치과 홈페이지 콘셉트 프로젝트</div>
    <h1 class="serif">어떤 진료를 하는지<br><em>보여주는 홈페이지</em></h1>
    <p>흔한 홍보 문구 대신, 진료 철학과 강점을 전합니다</p>
  </div>
  <div class="t-devices">
    <div class="laptop t-laptop"><div class="screen"><img src="{C}desk-hero.png"></div><div class="base"></div></div>
    <div class="phone t-phone"><img src="{C}mob-hero.png"></div>
  </div>
  <div class="t-chips"><span class="chip">콘셉트 기획</span><span class="chip">증상 중심 진료 안내</span><span class="chip">PC·모바일 반응형</span></div>
</div>""", """
body{height:1200px;overflow:hidden}
.t{position:relative;width:1200px;height:1200px;background:radial-gradient(120% 80% at 80% 100%,#dfe8f1 0%,#f6f4ef 60%)}
.t-copy{position:absolute;left:90px;top:96px}
.t-tag{display:inline-block;padding:10px 18px;border-radius:999px;background:var(--ink);color:#fff;font:600 20px/1 'Pretendard Variable';letter-spacing:.5px}
.t h1{font-weight:500;font-size:80px;line-height:1.3;letter-spacing:-2.6px;margin-top:34px}
.t h1 em{font-style:normal;color:var(--accent)}
.t-copy p{font-size:26px;color:var(--muted);margin-top:26px;letter-spacing:-.3px}
.t-laptop{position:absolute;left:110px;top:560px;width:840px}
.t-phone{position:absolute;right:90px;top:500px;width:250px}
.t-chips{position:absolute;left:90px;bottom:70px;display:flex;gap:12px}
""")

# ---------- 01 인트로 + 기획 포인트 목차
idx = ''.join(f'<li><b>{n}</b><div><h4>{t}</h4><p>{d}</p></div></li>' for n, t, d in POINTS)
page('detail-01', 1000, f"""
<div class="sec center" style="padding-bottom:60px">
  <div class="eyebrow">CONCEPT PROJECT</div>
  <h2>아는치과<br><span class="sub">치과 홈페이지 콘셉트 프로젝트</span></h2>
  <p class="quote serif">좋은 진료를 한다는 말보다,<br><em>어떤 진료를 하는지</em> 보여주는 홈페이지.</p>
  <p class="lead">흔한 홍보 문구 대신 치과만의 진료 철학과 차별화된 강점을<br>환자에게 전달하도록 기획했습니다.</p>
</div>
<div style="padding:0 70px;position:relative;height:560px">
  <div class="laptop" style="width:760px;margin-left:20px"><div class="screen"><img src="{C}desk-hero.png"></div><div class="base"></div></div>
  <div class="phone" style="position:absolute;right:70px;top:90px;width:220px"><img src="{C}mob-hero.png"></div>
</div>
<div class="sec" style="padding-top:80px">
  <div class="idx">
    <div class="idx-h"><span class="eyebrow">KEY POINTS</span><h3 class="serif">주요 기획 포인트</h3></div>
    <ol>{idx}</ol>
  </div>
  <p class="note" style="margin-top:22px">※ 판매용 샘플(콘셉트) 프로젝트입니다. 병원 정보는 예시이며, 의료진·사진은 AI 예시 이미지입니다.</p>
</div>""", """
h2 .sub{display:block;font:500 26px/1.4 'Pretendard Variable';letter-spacing:-.4px;color:var(--muted);margin-top:10px}
.quote{font-size:36px;line-height:1.5;letter-spacing:-1px;margin-top:46px}
.quote em{font-style:normal;color:var(--accent)}
.lead{margin-top:26px}
.idx{background:var(--ink);color:#fff;border-radius:22px;padding:50px 50px 26px}
.idx .eyebrow{color:#9fc0de}
.idx .eyebrow:after{background:#9fc0de}
.idx-h h3{font-size:38px;font-weight:500;letter-spacing:-1px;margin-top:22px}
.idx ol{list-style:none;margin-top:28px}
.idx li{display:grid;grid-template-columns:70px 1fr;gap:6px;padding:22px 0;border-top:1px solid #ffffff22}
.idx li b{font:500 30px/1.1 'Noto Serif KR',serif;color:#9fc0de}
.idx h4{font-size:24px;font-weight:700}
.idx li p{font-size:18px;line-height:1.6;color:#c9d6e3;margin-top:6px}
""")

def hdr(eyebrow, title):
    return f'<div class="sec center" style="padding-bottom:70px"><div class="eyebrow">{eyebrow}</div><h2>{title}</h2></div>'

# ---------- 02: 포인트 1·2
page('detail-02', 1000, hdr('KEY POINTS 01 — 02', '병원의 <em>방향</em>을 먼저,<br>환자의 <em>고민</em>에서 출발.')
     + point(*POINTS[0][:1], 'POINT 01', POINTS[0][1], POINTS[0][2] + "<br>메인 문구 '이 동네, 아는 치과의사가 생겼습니다.'와 진료 약속 3가지.",
             shot(C2 + 'p1-hero.png') + shot(C2 + 'p1-promise.png', '메인 배너 · 진료 약속'))
     + point(POINTS[1][0], 'POINT 02', POINTS[1][1], POINTS[1][2] + '<br>증상을 누르면 해당 치료와 아는치과의 진료 방식이 함께 열립니다.',
             shot(C2 + 'p2-symptom.png', '증상별 진료 안내')))

# ---------- 03: 포인트 3·4
page('detail-03', 1000, hdr('KEY POINTS 03 — 04', '처음 가는 치과가<br><em>낯설지 않도록.</em>')
     + point(POINTS[2][0], 'POINT 03', POINTS[2][1], POINTS[2][2] + '<br>검사 장비마다 무엇을 보는지도 사진과 함께 설명합니다.',
             shot(C2 + 'p3-visit.png', '첫 방문 안내 · 검사 안내'))
     + point(POINTS[3][0], 'POINT 04', POINTS[3][1], POINTS[3][2] + '<br>건강보험 스케일링 안내와 시린 부위 배려, 불소도포까지.',
             shot(C2 + 'p4-scaling.png', '스케일링 안내')))

# ---------- 04: 포인트 5·6
page('detail-04', 1000, hdr('KEY POINTS 05 — 06', '두려움은 줄이고,<br><em>자신 있는 진료</em>는 크게.')
     + point(POINTS[4][0], 'POINT 05', POINTS[4][1], POINTS[4][2] + '<br>마취 3단계 준비와 긴장이 큰 분을 위한 마음 케어.',
             shot(C2 + 'p5-comfort.png', '통증 케어'))
     + point(POINTS[5][0], 'POINT 06', POINTS[5][1], POINTS[5][2] + '<br>예시는 임플란트 — 식립 계획, 교합 설계, 치료 사례, 사후 관리.',
             shot(C2 + 'p6-implant.png', '대표 진료 · 임플란트')))

# ---------- 05: 모바일 + 상담 연결
mobs = [('mob-hero', '메인'), ('mob-doctor', '원장 소개'), ('mob-visit', '첫 방문 안내'), ('mob-symptoms', '통증 케어'), ('mob-implant', '임플란트'), ('mob-location', '오시는 길')]
phones = ''.join(f'<figure><div class="phone"><img src="{C}{f}.png"></div><figcaption>{t}</figcaption></figure>' for f, t in mobs)
page('detail-05', 1000, f"""
{hdr('MOBILE & CONTACT', '모바일에서도 읽기 좋게,<br>궁금하면 <em>바로 문의</em>하게.')}
<div class="grid">{phones}</div>
<div class="contact">
  <div class="c-img"><div class="phone"><img src="{C}mob-dock.png"></div><div class="phone"><img src="{C}mob-booking.png"></div></div>
  <ul>
    <li><b>따라다니는 상담 버튼</b>전화 · 카카오톡 · 네이버 톡톡</li>
    <li><b>예약 신청서</b>희망 진료·날짜·시간대 접수, 개인정보 동의</li>
    <li><b>고정 메뉴</b>원하는 진료 안내로 바로 이동</li>
    <li><b>반응형</b>휴대폰부터 PC까지 5개 화면 폭 점검</li>
  </ul>
</div>
<p class="closing serif">좋은 진료를 한다는 말보다,<br><em>어떤 진료를 하는지</em> 보여드립니다.</p>
<div style="height:110px"></div>""", """
.grid{display:grid;grid-template-columns:repeat(3,230px);justify-content:center;gap:46px 50px}
figure .phone{border-radius:34px;padding:9px}
figure .phone img{border-radius:26px}
figcaption{text-align:center;margin-top:16px;font-size:19px;font-weight:600}
.contact{margin:90px 70px 0;background:#fff;border:1px solid var(--line);border-radius:22px;padding:44px;display:grid;grid-template-columns:400px 1fr;gap:36px;align-items:center}
.c-img{display:flex;gap:16px}
.c-img .phone{width:190px;border-radius:30px;padding:8px}
.c-img .phone img{border-radius:23px}
.contact ul{list-style:none}
.contact li{display:flex;flex-direction:column;gap:6px;padding:18px 0;border-top:1px solid var(--line);font-size:18px;color:var(--muted);line-height:1.5}
.contact li:first-child{border:0}
.contact li b{font-size:22px;color:var(--ink)}
.closing{text-align:center;font-size:34px;line-height:1.5;margin-top:90px;letter-spacing:-1px}
.closing em{font-style:normal;color:var(--accent)}
""")
print('v2 ok')
