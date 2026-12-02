# v3: the user's editorial layout, rebuilt with real site captures and corrected copy.
import os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'v3')
C = 'file://' + D + '/crops3/'

HEAD = """<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700&family=Cormorant+Garamond:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#f7f4ef;--ink:#16263d;--muted:#4f5b6a;--accent:#2c628e;--rule:#7b8796}
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(w)spx;background:radial-gradient(90%% 60%% at 100%% 0%%,#efeae2 0%%,transparent 60%%),radial-gradient(80%% 50%% at 0%% 100%%,#efeae2 0%%,transparent 60%%),var(--bg);color:var(--ink);font-family:'Pretendard Variable',Pretendard,sans-serif;-webkit-font-smoothing:antialiased;word-break:keep-all}
.serif{font-family:'Noto Serif KR',serif}
%(css)s
</style></head><body>%(body)s</body></html>"""

DETAIL_CSS = """
.top{display:flex;align-items:center;gap:40px;padding:44px 62px 0}
.top span{font:600 21px/1 'Cormorant Garamond',serif;letter-spacing:5px;color:var(--ink);white-space:nowrap}
.top i{flex:1;height:1px;background:var(--rule)}
.top b{font-weight:600;color:var(--accent)}
.dash{width:56px;height:2px;background:var(--ink);margin:0 auto}
.intro{text-align:center;padding:64px 70px 50px}
.intro h1{font:600 52px/1.35 'Noto Serif KR',serif;letter-spacing:-1.6px;margin-top:34px}
.intro p{font:400 22px/1.65 'Noto Serif KR',serif;color:var(--muted);margin-top:20px;letter-spacing:-.4px}
.card{margin:0 58px;padding:8px;background:#fff;border-radius:16px;border:1px solid #e8e1d6;box-shadow:0 18px 50px #2a1f1014}
.card img{display:block;width:100%;border-radius:10px}
.outro{text-align:center;padding:56px 70px 52px}
.outro p{font:500 25px/1.65 'Noto Serif KR',serif;letter-spacing:-.6px;margin-top:30px}
.foot{margin:0 62px;border-top:1px solid var(--rule);padding:26px 0 40px;text-align:center;font:600 18px/1 'Pretendard Variable';letter-spacing:5px;color:var(--ink)}
.foot em{font:600 20px/1 'Cormorant Garamond',serif;font-style:normal;letter-spacing:6px}
"""

def detail(n, title, desc, img, outro):
    body = f"""
<div class="top"><span>DENTALPAGE</span><i></i><span>PORTFOLIO / <b>{n:02d}</b></span></div>
<div class="intro"><div class="dash"></div><h1>{title}</h1><p>{desc}</p></div>
<div class="card"><img src="{C}{img}"></div>
<div class="outro"><div class="dash"></div><p>{outro}</p></div>
<div class="foot"><em>ANEUN DENTAL</em> · 자체 기획 콘셉트 프로젝트</div>"""
    open(os.path.join(OUT, f'detail-{n:02d}.html'), 'w').write(HEAD % {'w': 1122, 'css': DETAIL_CSS, 'body': body})

detail(1, '치과만의 콘셉트와 특별함을<br>소개하는 첫 화면',
       '흔한 홍보 문구가 아닌, 이 치과만의 진료 방향과 특별함을 분명하게 전달해<br>다른 치과와 구별되는 경쟁력을 보여주는 첫 화면입니다.',
       'c1.png', '첫 화면에서부터 치과만의 분위기와 진료에 대한 태도,<br>그리고 고유한 콘셉트가 기억에 남도록 풀어낸 디자인입니다.')
detail(2, '환자의 증상에서 시작해<br>원장님만의 진료를 소개하는 구성',
       '환자가 불편한 증상을 먼저 고르면, 그에 맞는 치료와 병원의 진료 방식을<br>자연스럽게 이해하도록 설계했습니다.',
       'c2.png', '증상 기반 내비게이션으로 환자의 불편함을 먼저 듣고,<br>이어 원장님의 진료 철학과 구체적인 치료 과정을 소개합니다.')
detail(3, '첫 방문 전부터 친숙해지는 흐름 설계',
       "치과에 오기 전 홈페이지에서 먼저 분위기와 흐름을 익히며,<br>'먼저 듣고 · 검사하고 · 충분히 설명하는' 과정을 미리 그려볼 수 있게 했습니다.",
       'c3.png', '환자가 홈페이지에서부터 치과의 진료 흐름을 익히고,<br>실제 방문 전 심리적 거리감을 줄일 수 있도록 구성했습니다.')
detail(4, '가볍게 첫 방문을 여는 스케일링 섹션',
       '가장 부담 없이 시작할 수 있는 기본 진료를 친근하게 소개해<br>첫 내원을 유도하는 구성입니다.',
       'c4.png', '익숙하고 부담이 적은 스케일링을 중심으로 소개해<br>첫 상담과 내원으로 이어지기 쉽게 만든 섹션입니다.')
detail(5, '환자의 두려움을 줄이는 통증저감 안내',
       '치료 전에 어떤 과정을 거치는지, 어떤 배려가 준비되어 있는지 미리 보여주어<br>환자의 불안을 줄이고 보다 편안한 진료를 돕는 섹션입니다.',
       'c5.png', '치료 전 과정을 미리 안내해 환자가 예측 가능성을 느끼고,<br>심리적으로 안심할 수 있도록 설계했습니다.')
detail(6, '가장 자신 있는 진료를 강조하는<br>대표 진료 섹션',
       '병원의 대표 진료를 한 번 더 선명하게 보여주며, 사례와 시각 자료를 통해<br>전문성과 신뢰를 강화하는 구성입니다.',
       'c6.png', '가장 강점 있는 진료를 사례와 근거 중심으로 다시 보여주어,<br>병원의 전문성을 더욱 분명하게 전달합니다.')

# ---------- 대표이미지 1200x1200
ICONS = {
    'target': '<circle cx="16" cy="16" r="12"/><circle cx="16" cy="16" r="6"/><path d="M16 16l11-11M22 5h5v5"/>',
    'chat': '<path d="M16 5c6.6 0 12 4.3 12 9.6s-5.4 9.6-12 9.6c-1.2 0-2.3-.1-3.4-.4L7 27l1.3-5C5.6 20.3 4 17.6 4 14.6 4 9.3 9.4 5 16 5z"/><circle cx="11" cy="14.6" r=".9" fill="currentColor"/><circle cx="16" cy="14.6" r=".9" fill="currentColor"/><circle cx="21" cy="14.6" r=".9" fill="currentColor"/>',
    'heart': '<path d="M16 27S4 19.6 4 11.8C4 8 7 5 10.6 5c2.3 0 4.3 1.2 5.4 3 1.1-1.8 3.1-3 5.4-3C25 5 28 8 28 11.8 28 19.6 16 27 16 27z"/>',
    'phone': '<rect x="9" y="3.5" width="14" height="25" rx="2.5"/><path d="M14 24.5h4"/>',
}
feats = [('target', '환자의 증상에서 출발하는<br>진료 안내'), ('chat', '진료 과정과 검사에 대한<br>쉽고 친절한 설명'),
         ('heart', '원장님의 진료 철학이<br>자연스럽게 전달되는 구성'), ('phone', 'PC · 모바일에 최적화된<br>반응형 홈페이지')]
fh = ''.join(f'<div class="f"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</svg><p>{t}</p></div>' for i, t in feats)
THUMB_CSS = """
body{height:1200px;overflow:hidden;background:radial-gradient(70% 50% at 50% 0%,#fbf9f5 0%,transparent 70%),radial-gradient(60% 40% at 100% 100%,#ece6dc 0%,transparent 70%),#f5f1ea}
.eb{display:flex;align-items:center;justify-content:center;gap:28px;padding-top:118px;font:600 25px/1 'Cormorant Garamond',serif;letter-spacing:10px;color:#2a3442}
.eb i{width:88px;height:1px;background:#8a93a0}
h1{text-align:center;font:700 74px/1.2 'Pretendard Variable';letter-spacing:-2.8px;margin-top:46px;color:#1d2633}
h1 em{font-style:normal;color:#17304f}
.sub{display:flex;justify-content:center;align-items:center;gap:30px;margin-top:28px;font:500 31px/1 'Pretendard Variable';color:#5c6470;letter-spacing:-.4px}
.sub i{width:1px;height:26px;background:#9aa2ad}
.laptop{position:absolute;left:52px;top:410px;width:830px}
.laptop .scr{background:#15191f;border-radius:26px 26px 0 0;padding:16px 16px 18px}
.laptop .scr img{display:block;width:100%;border-radius:4px}
.laptop .base{height:20px;margin:0 -38px;background:linear-gradient(#e3e5e8,#a9aeb5);border-radius:0 0 16px 16px;position:relative;box-shadow:0 26px 40px #2a1f101f}
.laptop .base:after{content:'';position:absolute;left:50%;top:0;width:120px;height:8px;margin-left:-60px;background:#c4c8cd;border-radius:0 0 8px 8px}
.phone{position:absolute;right:52px;top:448px;width:226px;height:448px;background:#15191f;border-radius:40px;padding:9px;box-shadow:0 26px 50px #2a1f1026}
.phone .in{width:100%;height:100%;border-radius:32px;overflow:hidden;position:relative;background:#fff}
.phone img{display:block;width:100%}
.phone .isl{position:absolute;top:9px;left:50%;width:70px;height:20px;margin-left:-35px;background:#15191f;border-radius:12px;z-index:2}
.feats{position:absolute;left:46px;right:46px;bottom:96px;display:grid;grid-template-columns:repeat(4,1fr)}
.f{display:flex;align-items:center;gap:14px;padding:0 18px;border-left:1px solid #c9ccd1;color:#1d3555}
.f:first-child{border:0;padding-left:0}
.f svg{flex:none;width:42px;height:42px}
.f p{font:500 18px/1.45 'Pretendard Variable';color:#1d2633;letter-spacing:-.4px}
"""
thumb = f"""
<div class="eb"><i></i>DENTALPAGE · PORTFOLIO<i></i></div>
<h1><em>환자의 고민</em>에서 시작하는 치과 홈페이지</h1>
<div class="sub">아는치과<i></i>Concept Project</div>
<div class="laptop"><div class="scr"><img src="{C}hero-desk.png"></div><div class="base"></div></div>
<div class="phone"><div class="in"><span class="isl"></span><img src="{C}hero-mob.png" style="margin-top:22px"></div></div>
<div class="feats">{fh}</div>"""
open(os.path.join(OUT, 'thumb.html'), 'w').write(HEAD % {'w': 1200, 'css': THUMB_CSS, 'body': thumb})
print('v3 ok')
