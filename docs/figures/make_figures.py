#!/usr/bin/env python3
"""Regenerate the SVG figures in docs/figures/ (run: python3 docs/figures/make_figures.py).

Values come from README.md, the tracked directory listing of 01-wireframe/, 02-spike/,
03-poc/ (including trash/) and 03-poc/sensing_webapp_v27/. Uses the vendored svgchart.py.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import svgchart as S
from svgchart import E

BLUE, GREEN, AMBER, RED, GREY, PURPLE, CYAN, PINK = '#2563eb', '#16a34a', '#d97706', '#dc2626', '#64748b', '#7c3aed', '#0891b2', '#db2777'
EXTRA = ('<style>.pt{font-size:13px;font-weight:700}.tag{font-size:10px;fill:#6b7280}'
         '.big{font-size:26px;font-weight:800}.kl{font-size:12px}'
         '.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:10px}'
         '@media (prefers-color-scheme: dark){.tag{fill:#9ca3af}}</style>')
ARROW = ('<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
         '<path d="M0,0 L6,3 L0,6 z" fill="#64748b"/></marker></defs>')


def pipeline():
    W, H = 760, 588
    o = [EXTRA, ARROW,
         '<text class="s" x="14" y="46">README.md의 최신 PoC(v27) 파일 역할 표 기준. 03-poc/sensing_webapp_v27에는 12개 파일(그중 PHP 8개)이 있습니다.</text>']
    steps = [
        ('1 · 메일함 — IMAP 또는 POP3', ['imap_client.php / pop3_client.php · DEFAULT_MAIL_PROTOCOL (IMAP 기본)'], BLUE, 54),
        ('2 · analyzer.php — Google Alerts 정리·프롬프트 구성', ['META: GROUP=…; CATEGORY=… 파싱', 'prompt.txt의 사용자 프롬프트를 메일 본문과 함께 전송'], CYAN, 68),
        ('3 · llm_client.php — cURL chat-completions 호출', ['llm-api-list.json active=openrouter → openai/gpt-4o', '인증 환경변수: OPENROUTER_API_KEY'], PURPLE, 68),
        ('4 · utils.php — 리포트 저장·라우팅', ['SAVE_BASE/regulation/* (거버넌스·계약·소송)', 'SAVE_BASE/asset/* (데이터·모델·에이전트)'], AMBER, 68),
        ('5 · HTML 리포트 저장', ['SAVE_BASE = /var/www/html/sensing (config.php)', 'LLM 요청/응답 로그 기록 (utils.php)'], GREEN, 64),
    ]
    x, w = 24, 436
    y = 62
    for i, (title, lines, col, h) in enumerate(steps):
        o.append(f'<rect class="card" x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/>'
                 f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2" fill="{col}"/>'
                 f'<text class="pt" x="{x+14}" y="{y+22}">{E(title)}</text>')
        for j, ln in enumerate(lines):
            o.append(f'<text class="s" x="{x+14}" y="{y+42+j*16}">{E(ln)}</text>')
        if i < len(steps) - 1:
            o.append(f'<line x1="{x+w/2}" y1="{y+h}" x2="{x+w/2}" y2="{y+h+11}" stroke="#64748b" stroke-width="1.8" marker-end="url(#ar)"/>')
        y += h + 15
    # right column
    sx, sw = 478, 258
    sy = 62
    cards = [
        ('index.php — 웹 UI', ['메일 목록·페이징 (limit 5–50)', '보기 · LLM 분석 · 삭제',
                              'API 관리: action=api_manage,', 'api_new, api_edit, api_save, api_delete',
                              '프롬프트 편집: action=prompt/save_prompt'], 148, BLUE),
        ('healthcheck.php', ['PHP 버전·확장 표시', '설정된 메일함 로그인 테스트'], 68, GREEN),
        ('config.php · llm-api-list.json', ['config.php: SAVE_BASE, LOG_DIR,', '.env 리더, API 목록 헬퍼',
                                            'llm-api-list.json: active + items[]', '(endpoint·model·auth_env·기본값)'], 106, CYAN),
        ('요구 사항 (README)', ['PHP 8 + imap, curl, mbstring', 'Apache/nginx + PHP-FPM', 'SAVE_BASE 쓰기 권한', '항목별 LLM API 키', '자동화 테스트 없음 · php -l로 점검'], 114, AMBER),
    ]
    for title, lines, h, col in cards:
        o.append(f'<rect class="card" x="{sx}" y="{sy}" width="{sw}" height="{h}" rx="9"/>'
                 f'<rect x="{sx}" y="{sy}" width="4" height="{h}" rx="2" fill="{col}"/>'
                 f'<text class="pt" x="{sx+12}" y="{sy+21}">{E(title)}</text>')
        for j, ln in enumerate(lines):
            o.append(f'<text class="s" x="{sx+12}" y="{sy+41+j*16}">{E(ln)}</text>')
        sy += h + 10
    o.append(f'<rect class="card" x="24" y="{y}" width="436" height="72" rx="9"/>'
             '<text class="pt" x="38" y="' + str(y + 22) + '">v27 파일 구성 (12개)</text>'
             '<text class="s" x="38" y="' + str(y + 40) + '">PHP 8개(index.php 40,935 B · pop3 8,922 · imap 7,201 · healthcheck 5,067 ·</text>'
             '<text class="s" x="38" y="' + str(y + 55) + '">analyzer 4,547 · config 2,912 · utils 2,009 · llm_client 1,847) + json·txt·md·bak</text>')
    body = ''.join(o)
    return S._wrap(W, H, 'sensing-automation v27 파이프라인 — 메일 → LLM 요약 → HTML 리포트', body,
                   'README.md §Repository layout · §Latest PoC · 03-poc/sensing_webapp_v27/ 파일 목록',
                   '최신 PoC v27의 메일 수집, LLM 요약, 분류 저장, 웹 UI 구성을 보여 주는 흐름도')


def stage_flow():
    W, H = 760, 452
    o = [EXTRA, ARROW,
         '<text class="s" x="14" y="46">저장소가 개발 단계별 디렉터리로 구성되어 있습니다 (README.md §Repository layout). 괄호 안은 추적 파일 수 실측.</text>']
    cols = [
        (24, '01-wireframe', '1개 파일', ['free-llm-api-alternatives.md', '공식 OpenAI / 대안 서비스', '(무료·부분 무료) / 직접 무료 사용', '(로컬·자체 서버) 조사 노트'], 112, BLUE),
        (270, '02-spike', '7개 파일 · 프로토타입 2개', ['llm-api/llm-api-unified.php', 'OpenAI / OpenRouter / Grok', '단일 PHP 엔드포인트 (README)',
                                                     'db-explorer/nl2sql2report.php', '자연어 → SELECT-only SQL', '(MariaDB, README)'], 156, CYAN),
        (516, '03-poc', '408개 파일', ['활성 9개 버전: v01 · v08 · v14 ·', 'v15 · v16 · v24 · v25 · v26 · v27(최신)',
                                     'trash/ 17개 디렉터리 · 313개 파일', '(미유지 · 일부 php -l 실패)',
                                     '저장소 전체 PHP 파일 278개'], 156, GREEN),
    ]
    cw = 220
    for i, (x, name, count, lines, h, col) in enumerate(cols):
        o.append(f'<rect class="card" x="{x}" y="62" width="{cw}" height="{h}" rx="10"/>'
                 f'<rect x="{x}" y="62" width="{cw}" height="5" rx="2" fill="{col}"/>'
                 f'<text class="pt" x="{x+12}" y="88" style="fill:{col}">{E(name)}</text>'
                 f'<text class="v" x="{x+12}" y="106">{E(count)}</text>')
        for j, ln in enumerate(lines):
            o.append(f'<text class="s" x="{x+12}" y="{126+j*17}">{E(ln)}</text>')
        if i < 2:
            o.append(f'<line x1="{x+cw}" y1="126" x2="{x+cw+21}" y2="126" stroke="#64748b" stroke-width="1.8" marker-end="url(#ar)"/>')
    # stage artifact spectrum
    o.append('<text class="pt" x="24" y="264">README의 소프트웨어 개발 산출물 11단계 흐름 — 이 저장소가 실제로 쓰는 단계 표시</text>')
    stages = ['Wireframe', 'Prototype', 'Demo', 'Spike/PoC', 'Feasibility', 'Skeleton',
              'MVP', 'Alpha', 'Beta', 'RC', 'GA']
    hi = {'Wireframe', 'Spike/PoC'}
    # split into two rows of 6 and 5
    for i, st in enumerate(stages):
        r, c = divmod(i, 6)
        x = 24 + c * 120
        y = 280 + r * 46
        active = st in hi
        fill = BLUE if active else '#64748b'
        o.append(f'<rect x="{x}" y="{y}" width="112" height="34" rx="7" fill="{fill}" opacity="{1 if active else 0.35}"/>'
                 f'<text class="v" x="{x+56}" y="{y+22}" text-anchor="middle" style="fill:#fff">{E(st)}</text>')
    o.append('<rect x="24" y="372" width="14" height="14" rx="3" fill="#2563eb"/>'
             '<text class="s" x="44" y="383">이 저장소의 실제 단계 (01-wireframe, 02-spike, 03-poc)</text>'
             '<rect x="330" y="372" width="14" height="14" rx="3" fill="#64748b" opacity="0.35"/>'
             '<text class="s" x="350" y="383">README가 설명만 하는 나머지 단계 (해당 디렉터리 없음)</text>'
             '<text class="s" x="24" y="410">README §3 Progression Order: Wireframe → Prototype → Demo → Spike/PoC → Feasibility → Skeleton → MVP → Alpha → Beta → RC → GA</text>')
    body = ''.join(o)
    return S._wrap(W, H, '저장소 단계 흐름 — 01-wireframe → 02-spike → 03-poc', body,
                   'README.md §Repository layout · §Software Development Artifacts by Stage · git ls-files',
                   'sensing-automation의 3개 개발 단계와 README가 설명하는 11단계 산출물 흐름')


def version_timeline():
    labels = ['v01', 'v08', 'v14', 'v15', 'v16', 'v24', 'v25', 'v26', 'v27']
    vals = [6, 9, 11, 11, 12, 11, 12, 11, 12]
    return S.bars('PoC 버전별 디렉터리 파일 수 (활성 9개 버전)',
                  labels, vals, '개',
                  source='03-poc/sensing_webapp_v*/ 파일 수 실측 · trash/ 17개 디렉터리 313개 파일은 별도 보관',
                  w=760, h=340,
                  colors=[BLUE] * 8 + [GREEN])


def dashboard():
    W = 760
    kpis = [
        ('420', '추적 파일 전체', 'git ls-files'),
        ('3', '개발 단계', '01-wireframe · 02-spike · 03-poc'),
        ('2', 'spike 프로토타입', 'llm-api · db-explorer'),
        ('9', '활성 PoC 버전', 'v01 … v27'),
        ('17', 'trash 디렉터리', '313개 파일 (미유지)'),
        ('278', 'PHP 파일 전체', '저장소 git ls-files'),
        ('12', '최신 v27 파일', '그중 PHP 8개'),
        ('2', '설정된 LLM 엔드포인트', 'openrouter · hfrouter-kimi'),
    ]
    colors = [BLUE, CYAN, PURPLE, GREEN, GREY, AMBER, PINK, GREEN]
    o = [EXTRA]
    y = 48
    per, gap = 4, 10
    cw = (W - 28 - (per - 1) * gap) / per
    for i, (val, lab, tag) in enumerate(kpis):
        r, c = divmod(i, per)
        x = 14 + c * (cw + gap)
        yy = y + r * 84
        col = colors[i % len(colors)]
        o.append(f'<rect class="card" x="{x:.1f}" y="{yy}" width="{cw:.1f}" height="74" rx="10"/>'
                 f'<rect x="{x:.1f}" y="{yy}" width="4" height="74" rx="2" fill="{col}"/>'
                 f'<text class="big" x="{x+12:.1f}" y="{yy+34}" style="fill:{col}">{E(val)}</text>'
                 f'<text class="kl" x="{x+12:.1f}" y="{yy+53}">{E(lab)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{yy+67}">{E(tag)}</text>')
    y += 2 * 84 + 10
    # file distribution bars
    o.append(f'<rect class="card" x="14" y="{y}" width="430" height="150" rx="10"/>'
             f'<text class="pt" x="26" y="{y+23}">최상위 디렉터리별 추적 파일 (루트 3개: README.md, LICENSE, .gitignore)</text>')
    dist = [('03-poc', 408, GREEN), ('02-spike', 7, CYAN), ('01-wireframe', 1, BLUE), ('assets', 1, AMBER)]
    mx = 408
    for i, (lab, n, col) in enumerate(dist):
        ry = y + 42 + i * 25
        bw = 250 * n / mx
        o.append(f'<text class="l" x="130" y="{ry+13}" text-anchor="end">{E(lab)}</text>'
                 f'<rect x="138" y="{ry+1}" width="{max(bw,2):.1f}" height="16" rx="4" fill="{col}"/>'
                 f'<text class="v" x="{144+bw:.1f}" y="{ry+14}">{n}</text>')
    # v27 files panel
    x2 = 454
    o.append(f'<rect class="card" x="{x2}" y="{y}" width="{W-14-x2}" height="150" rx="10"/>'
             f'<text class="pt" x="{x2+12}" y="{y+23}">v27 구성 파일 12개</text>')
    v27 = ['analyzer.php', 'config.php', 'healthcheck.php', 'imap_client.php', 'index.php (+ .bak)',
           'llm-api-list.json', 'llm_client.php', 'pop3_client.php', 'prompt.txt', 'README.md', 'utils.php']
    for i, f in enumerate(v27):
        col = i % 2
        row = i // 2
        o.append(f'<text class="mono" x="{x2+12+col*142}" y="{y+44+row*18}">{E(f)}</text>')
    y += 150 + 12
    # stage / API notes
    o.append(f'<rect class="card" x="14" y="{y}" width="{W-28}" height="92" rx="10"/>'
             f'<text class="pt" x="26" y="{y+23}">v27 LLM API 설정 (llm-api-list.json)</text>'
             f'<text class="l" x="26" y="{y+45}">active: openrouter — openai/gpt-4o · max_tokens 256 · temperature 0.2 · auth OPENROUTER_API_KEY</text>'
             f'<text class="l" x="26" y="{y+65}">대안: hfrouter-kimi — moonshotai/Kimi-K2-Instruct-0905:together · max_tokens 512 · temperature 0.2 · HF_TOKEN</text>'
             f'<text class="s" x="26" y="{y+83}">출처: 03-poc/sensing_webapp_v27/llm-api-list.json · 실행: php -S localhost:8000 -t 03-poc/sensing_webapp_v27</text>')
    y += 92
    return S._wrap(W, y + 30, 'sensing-automation 저장소 현황 — 단계·버전·파일 실측', ''.join(o),
                   'README.md · git ls-files · 03-poc/sensing_webapp_v27/llm-api-list.json',
                   'sensing-automation의 파일 수, 개발 단계, PoC 버전, v27 구성과 LLM API 설정')


if __name__ == '__main__':
    S.save(os.path.join(HERE, 'sensing-pipeline.svg'), pipeline())
    S.save(os.path.join(HERE, 'sensing-stage-flow.svg'), stage_flow())
    S.save(os.path.join(HERE, 'sensing-version-timeline.svg'), version_timeline())
    S.save(os.path.join(HERE, 'sensing-dashboard.svg'), dashboard())
    print('wrote 4 SVGs to', HERE)
