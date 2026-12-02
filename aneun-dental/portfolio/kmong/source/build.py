# Writes the Kmong portfolio image pages (HTML) next to this file.
import os
D = os.path.dirname(os.path.abspath(__file__))
C = 'file://' + D + '/crops/'

BASE = """<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#f6f4ef;--ink:#1b3048;--muted:#5d6b7c;--accent:#2c628e;--line:#dfe4ea;--soft:#eaf0f6}
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(w)spx;background:var(--bg);color:var(--ink);font-family:'Pretendard Variable',Pretendard,sans-serif;-webkit-font-smoothing:antialiased;word-break:keep-all}
.serif{font-family:'Noto Serif KR',serif}
.eyebrow{font:600 15px/1 'Pretendard Variable';letter-spacing:4px;color:var(--accent)}
.eyebrow:after{content:'';display:block;width:36px;height:2px;background:var(--accent);margin-top:16px}
.center .eyebrow:after{margin:16px auto 0}
h2{font:500 52px/1.38 'Noto Serif KR',serif;letter-spacing:-1.6px;margin-top:26px}
h2 em{font-style:normal;color:var(--accent)}
.lead{font-size:22px;line-height:1.7;color:var(--muted);margin-top:20px}
.sec{padding:110px 80px}
.center{text-align:center}
/* devices */
.laptop{position:relative}
.laptop .screen{background:#11161d;border-radius:18px 18px 0 0;padding:14px 14px 0}
.laptop .screen img{display:block;width:100%%;border-radius:6px 6px 0 0}
.laptop .base{height:18px;background:linear-gradient(#d9dde3,#b9bfc7);border-radius:0 0 14px 14px;margin:0 -40px;box-shadow:0 30px 60px #1b304826}
.phone{background:#11161d;border-radius:44px;padding:12px;box-shadow:0 30px 60px #1b304833}
.phone img{display:block;width:100%%;border-radius:33px}
.shadow{box-shadow:0 30px 70px #1b304824}
.chip{display:inline-flex;align-items:center;height:44px;padding:0 20px;border-radius:999px;background:#fff;border:1px solid var(--line);font:600 18px/1 'Pretendard Variable';color:var(--ink)}
.note{font-size:15px;color:#8a95a3;line-height:1.6}
%(css)s
</style></head><body>%(body)s</body></html>"""

def page(name, w, body, css=''):
    open(os.path.join(D, name + '.html'), 'w').write(BASE % {'w': w, 'body': body, 'css': css})

# ---------- 대표이미지 1200x1200
page('thumb', 1200, f"""
<div class="t">
  <div class="t-copy">
    <div class="t-tag">치과 홈페이지 제작</div>
    <h1 class="serif">환자가 편하게 묻는<br><em>치과 홈페이지</em></h1>
    <p>반응형 원페이지 · 상담/예약 연결 · 식스샵 구축</p>
  </div>
  <div class="t-devices">
    <div class="laptop t-laptop"><div class="screen"><img src="{C}desk-hero.png"></div><div class="base"></div></div>
    <div class="phone t-phone"><img src="{C}mob-hero.png"></div>
  </div>
  <div class="t-chips"><span class="chip">PC·모바일 반응형</span><span class="chip">전화·카톡·톡톡 상담</span><span class="chip">예약 신청서</span></div>
</div>""", """
body{height:1200px;overflow:hidden}
.t{position:relative;width:1200px;height:1200px;background:radial-gradient(120% 80% at 80% 100%,#dfe8f1 0%,#f6f4ef 60%)}
.t-copy{position:absolute;left:90px;top:96px}
.t-tag{display:inline-block;padding:10px 18px;border-radius:999px;background:var(--ink);color:#fff;font:600 20px/1 'Pretendard Variable';letter-spacing:.5px}
.t h1{font-weight:500;font-size:84px;line-height:1.3;letter-spacing:-2.6px;margin-top:34px}
.t h1 em{font-style:normal;color:var(--accent)}
.t-copy p{font-size:26px;color:var(--muted);margin-top:26px;letter-spacing:-.3px}
.t-laptop{position:absolute;left:110px;top:560px;width:840px}
.t-phone{position:absolute;right:90px;top:500px;width:250px}
.t-chips{position:absolute;left:90px;bottom:70px;display:flex;gap:12px}
""")

# ---------- 상세 01: 개요
info = [('업종', '치과 (1인 원장 동네 치과 콘셉트)'), ('구성', '원페이지 · 9개 섹션 + 예약 신청서'), ('플랫폼', '식스샵 (커스텀 블록 10종 직접 개발)'),
        ('작업 범위', '기획 · 카피 · 디자인 · 퍼블리싱 · 반응형 · 운영 설정')]
rows = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in info)
page('detail-01', 1000, f"""
<div class="sec center" style="padding-bottom:60px">
  <div class="eyebrow">PROJECT</div>
  <h2>아는치과 홈페이지</h2>
  <p class="lead">"이 동네, 아는 치과의사가 생겼습니다."<br>치료를 정하기 전에 편하게 물어볼 수 있는 치과를 화면으로 옮겼습니다.</p>
</div>
<div style="padding:0 70px;position:relative;height:560px">
  <div class="laptop" style="width:760px;margin-left:20px"><div class="screen"><img src="{C}desk-hero.png"></div><div class="base"></div></div>
  <div class="phone" style="position:absolute;right:70px;top:90px;width:220px"><img src="{C}mob-hero.png"></div>
</div>
<div class="sec" style="padding-top:70px">
  <dl class="info">{rows}</dl>
  <p class="note" style="margin-top:18px">※ 판매용 샘플(데모) 프로젝트입니다. 병원 정보는 예시이며, 의료진·사진은 AI 예시 이미지입니다.</p>
  <div class="dir">
    <div><b>01</b><h3>신뢰감 있는 네이비 톤</h3><p>병원 특유의 차가움 대신, 흰 배경에 깊은 네이비 한 가지 색만 써서 차분하게.</p></div>
    <div><b>02</b><h3>설명하는 말투의 카피</h3><p>'최고'·'통증 없는' 같은 과장 대신 '먼저 설명합니다'처럼 의료광고 기준을 지키는 문장.</p></div>
    <div><b>03</b><h3>사진 중심, 넉넉한 여백</h3><p>세리프 헤드라인과 큰 진료 장면 사진으로 에디토리얼한 분위기.</p></div>
  </div>
</div>""", """
.info{background:#fff;border-radius:18px;padding:12px 36px;border:1px solid var(--line)}
.info div{display:grid;grid-template-columns:150px 1fr;padding:22px 0;border-bottom:1px solid var(--line);font-size:21px}
.info div:last-child{border:0}
.info dt{color:var(--muted)}
.info dd{font-weight:600}
.dir{display:grid;gap:18px;margin-top:60px}
.dir>div{background:var(--ink);color:#fff;border-radius:18px;padding:34px 36px;display:grid;grid-template-columns:70px 1fr;column-gap:10px}
.dir b{grid-row:1/3;font:500 34px/1 'Noto Serif KR',serif;color:#9fc0de}
.dir h3{font-size:25px;font-weight:600}
.dir p{font-size:19px;line-height:1.65;color:#c9d6e3;margin-top:8px}
""")

# ---------- 상세 02: 전체 구성 (PC 전체 페이지를 두 단으로)
sections = ['메인 배너', '진료 약속', '원장 소개', '첫 방문 안내', '통증 케어', '증상별 진료', '임플란트', '오시는 길', '푸터·예약 안내']
chips = ''.join(f'<span class="chip"><b>{i+1:02d}</b>{s}</span>' for i, s in enumerate(sections))
page('detail-02', 1000, f"""
<div class="sec center" style="padding-bottom:50px">
  <div class="eyebrow">STRUCTURE</div>
  <h2>환자의 질문 순서대로<br><em>한 페이지에</em> 담았습니다.</h2>
  <p class="lead">누구인지 → 처음 가면 무엇을 하는지 → 내 증상은 → 어디로 가면 되는지</p>
  <div class="chips">{chips}</div>
</div>
<div class="cols"><div class="col"><img src="{C}desk-full.png"></div><div class="col"><img src="{C}desk-full.png" class="second"></div></div>
<p class="note center" style="padding:28px 0 90px">PC 화면 전체 (왼쪽 → 오른쪽 순서)</p>
""", """
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:40px}
.chip b{color:var(--accent);margin-right:8px;font-weight:700}
.cols{display:flex;gap:28px;justify-content:center;padding:0 60px}
.col{width:410px;height:1675px;overflow:hidden;border-radius:14px;background:#fff;box-shadow:0 24px 60px #1b304822;position:relative}
.col img{display:block;width:410px}
.col .second{position:absolute;top:-1673px;left:0}
""")

# ---------- 상세 03: 모바일
mobs = [('mob-hero', '메인'), ('mob-doctor', '원장 소개'), ('mob-visit', '첫 방문 안내'), ('mob-symptoms', '통증 케어'), ('mob-implant', '임플란트'), ('mob-location', '오시는 길')]
phones = ''.join(f'<figure><div class="phone"><img src="{C}{f}.png"></div><figcaption>{t}</figcaption></figure>' for f, t in mobs)
page('detail-03', 1000, f"""
<div class="sec center" style="padding-bottom:60px">
  <div class="eyebrow">MOBILE</div>
  <h2>환자 대부분이 보는<br><em>모바일 화면</em>부터.</h2>
  <p class="lead">PC 레이아웃을 줄인 것이 아니라, 모바일에서 읽기 좋게 따로 다듬었습니다.<br>360 · 390 · 768 · 1024 · 1440px 화면에서 모두 점검했습니다.</p>
</div>
<div class="grid">{phones}</div>
<div style="height:100px"></div>""", """
.grid{display:grid;grid-template-columns:repeat(3,250px);justify-content:center;gap:56px 44px}
figure .phone{border-radius:38px;padding:10px}
figure .phone img{border-radius:29px}
figcaption{text-align:center;margin-top:18px;font-size:20px;font-weight:600}
""")

# ---------- 상세 04: 상담·예약 기능
page('detail-04', 1000, f"""
<div class="sec center" style="padding-bottom:60px">
  <div class="eyebrow">CONVERSION</div>
  <h2>마음이 움직인 순간,<br><em>바로 연락</em>할 수 있게.</h2>
</div>
<div class="feat">
  <div class="f-text"><span class="num">01</span><h3>따라다니는 상담 버튼</h3><p>두 번째 섹션부터 화면 오른쪽 아래에 고정됩니다.<br>전화 · 카카오톡 · 네이버 톡톡을 한 번에.<br>'상담하기'로 접고 펼 수 있어요.</p></div>
  <div class="f-img"><div class="phone" style="width:300px"><img src="{C}mob-dock.png"></div></div>
</div>
<div class="wide"><img src="{C}desk-dock.png" class="shadow"></div>
<div class="feat rev">
  <div class="f-img"><div class="phone" style="width:300px"><img src="{C}mob-booking.png"></div></div>
  <div class="f-text"><span class="num">02</span><h3>예약 신청서</h3><p>이름 · 연락처 · 희망 진료 · 날짜 · 시간대를<br>한 화면에서 받습니다.</p>
    <ul><li>연락처 자동 하이픈, 빠진 항목 안내</li><li>개인정보 수집·이용 동의</li><li>신청 내용은 운영자만 보는 게시판에 접수 + 알림</li><li>네이버 예약 · 전화 버튼 함께 제공</li></ul></div>
</div>
<div class="sec" style="padding-top:40px">
  <div class="mini">
    <div><b>03</b><h4>헤더 메뉴 고정</h4><p>스크롤해도 메뉴와 예약하기 버튼이 항상 위에.</p></div>
    <div><b>04</b><h4>누르면 바로 전화</h4><p>푸터 · 오시는 길 · 신청서의 번호가 모두 전화 연결.</p></div>
    <div><b>05</b><h4>네이버 연결</h4><p>네이버 예약 · 플레이스 링크를 설정 칸에 넣기만 하면 연결.</p></div>
    <div><b>06</b><h4>원장님이 직접 수정</h4><p>사진 · 전화번호 · 링크는 식스샵 편집 화면에서 바로 변경.</p></div>
  </div>
</div>""", """
.feat{display:grid;grid-template-columns:1fr 330px;gap:40px;align-items:center;padding:20px 90px 70px}
.feat.rev{grid-template-columns:330px 1fr}
.num{font:500 40px/1 'Noto Serif KR',serif;color:var(--accent)}
.f-text h3{font-size:34px;font-weight:700;letter-spacing:-.8px;margin-top:16px}
.f-text p{font-size:20px;line-height:1.75;color:var(--muted);margin-top:16px}
.f-text ul{margin-top:22px;padding-left:0;list-style:none}
.f-text li{font-size:19px;line-height:1.6;padding:10px 0 10px 30px;position:relative;border-top:1px solid var(--line)}
.f-text li:before{content:'';position:absolute;left:4px;top:19px;width:12px;height:7px;border-left:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:rotate(-45deg)}
.wide{padding:0 70px 90px}
.wide img{display:block;width:100%;border-radius:14px}
.mini{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.mini>div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:30px}
.mini b{font:500 26px/1 'Noto Serif KR',serif;color:var(--accent)}
.mini h4{font-size:23px;margin-top:14px}
.mini p{font-size:18px;line-height:1.65;color:var(--muted);margin-top:8px}
""")

# ---------- 상세 05: 품질·진단 반영
page('detail-05', 1000, """
<div class="sec center" style="padding-bottom:60px">
  <div class="eyebrow">QUALITY</div>
  <h2>만들고 끝내지 않고,<br><em>진단하고 고쳤습니다.</em></h2>
  <p class="lead">홈페이지 진단 결과에서 나온 부족한 점을 하나씩 수정했습니다.</p>
</div>
<div class="sec" style="padding-top:0">
  <div class="stats">
    <div><span class="k">페이지 용량</span><span class="v"><s>6.0MB</s> → <b>0.7MB</b></span><span class="d">사진 압축·분리로 모바일 첫 화면을 가볍게</span></div>
    <div><span class="k">모바일 본문 글자</span><span class="v"><s>12px</s> → <b>14px</b></span><span class="d">원장 약력 · 검사 설명 · 진료시간</span></div>
    <div><span class="k">점검한 화면 폭</span><span class="v"><b>5종</b></span><span class="d">360 · 390 · 768 · 1024 · 1440px</span></div>
    <div><span class="k">연락 경로</span><span class="v"><b>4가지</b></span><span class="d">전화 · 카카오톡 · 네이버 톡톡 · 예약 신청서</span></div>
  </div>
  <div class="list">
    <h3>함께 챙긴 것</h3>
    <ul>
      <li><b>검색 노출</b>검색 결과 설명 문구 · 키워드 · 병원 정보(진료시간) 구조화 데이터</li>
      <li><b>의료광고 문구</b>단정 · 비교 · 과장 표현 없이 설명하는 문장으로</li>
      <li><b>접근성</b>버튼 높이 44px 이상, 키보드 이동, 움직임 줄이기 설정 대응</li>
      <li><b>보안 연결</b>https 기본 적용, 예약 신청 시 경고 문구 없음</li>
    </ul>
  </div>
  <p class="closing serif">병원의 말투가 보이는 홈페이지를 만듭니다.</p>
</div>""", """
.stats{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.stats>div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:34px 32px;display:flex;flex-direction:column;gap:12px}
.k{font-size:18px;color:var(--muted);font-weight:600}
.v{font-size:40px;font-weight:700;letter-spacing:-1px}
.v s{color:#a4adb8;font-weight:500;font-size:30px}
.v b{color:var(--accent)}
.d{font-size:17px;color:var(--muted);line-height:1.5}
.list{margin-top:50px;background:var(--ink);color:#fff;border-radius:20px;padding:44px 44px 30px}
.list h3{font-size:28px}
.list ul{list-style:none;margin-top:20px}
.list li{display:grid;grid-template-columns:140px 1fr;gap:10px;padding:16px 0;border-top:1px solid #ffffff22;font-size:19px;line-height:1.6;color:#d3dde8}
.list li b{color:#fff}
.closing{text-align:center;font-size:34px;margin-top:80px;letter-spacing:-1px}
""")
print('ok')
