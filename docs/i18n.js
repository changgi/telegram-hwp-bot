/*!
 * KO/EN bilingual switch — dictionary overlay, zero network requests.
 *
 *   <script src="i18n.js" data-theme="light" data-slot=".topbar__inner" defer></script>
 *
 * Reads ?lang=en · writes <html lang="en" data-lang="en"> so hub-nav.js follows.
 * The KO/EN control sits in the page header (data-slot) and falls back to a fixed pill.
 * Dictionary keys are Korean strings exactly as rendered; values are the English edition.
 * Inline markup (<em>, <b>, <a>) is allowed in values.
 */
(function () {
  'use strict';

  var DICT = {
"\"파일이 손상되었습니다\"를 세 번의 시도 끝에 해결한 과정을 표로 남김.": "The three-attempt path that fixed \"the file is corrupted\", kept as a table.",
"# 봇 없이 변환만": "# conversion only, no bot",
"/collect → 대화 → /stop. 그룹 채팅 멤버 발언이 발신자와 함께 모두 들어갑니다.": "/collect → talk → /stop. Every group member's message comes in with its sender.",
"BotFather 토큰 필요": "Needs a BotFather token",
"CLI 변환": "CLI conversion",
"Claude 웹세션 산출물을 정리한 공개 아카이브 · 원본 저장소 changgi/telegram-hwp-bot · GitHub Pages(docs/)로 게시": "A public archive of Claude web-session output · original repository <code>changgi/telegram-hwp-bot</code> · published with GitHub Pages (<code>docs/</code>)",
"Claude 웹세션 아카이브 · 업무 자동화 · 2026-12-06": "Claude web-session archive · office automation · 2026-12-06",
"GitHub 저장소": "GitHub repository",
"HWPX 손상 문제 해결 기록": "HWPX corruption post-mortem",
"OWPML 스펙을 손으로 맞추기보다 검증된 라이브러리": "Use a proven library rather than hand-fitting the OWPML spec",
"README 전문": "Full README",
"© 2026 송창기 · 공개 아카이브 저장소": "© 2026 Changgi Song · public archive repository",
"├── .env.example # TELEGRAM_BOT_TOKEN 자리표시자": "├── .env.example        # TELEGRAM_BOT_TOKEN placeholder",
"├── bot.py # 핸들러·채팅별 세션 관리": "├── bot.py              # handlers, per-chat sessions",
"├── config.py # A4 여백 · 맑은 고딕 10pt · 줄간격 160%": "├── config.py           # A4 margins · Malgun Gothic 10pt · 160% line spacing",
"├── hwpx_generator.py # TelegramMessage → HWPX": "├── hwpx_generator.py   # TelegramMessage → HWPX",
"├── utils.py # CLI (test · json · txt)": "├── utils.py            # CLI (test · json · txt)",
"✅ 정상 · 270줄 → 127줄": "✅ Works · 270 lines → 127 lines",
"결과": "Result",
"공개 전 점검": "Pre-publish check",
"공문 초안은 HWPX로": "draft the official memo in HWPX",
"교훈": "Lesson",
"구조": "Structure",
"구조와 규모": "Structure and scale",
"기능": "Features",
"동작": "Action",
"메시지 수·상위 발신자 5명·경과": "Message count, top five senders, elapsed time",
"메신저에서 끝난 일을 결재 문서로 옮기는 최단 경로": "The shortest path from a chat to an approval document",
"명령": "Command",
"명령 7종": "Seven commands",
"명령어 보기": "See the commands",
"문서 스타일": "Document style",
"문서 스타일 설정": "Set the document style",
"변경 이력": "Changelog",
"본문으로 건너뛰기": "Skip to content",
"봇 띄우기": "Start the bot",
"봇 명령": "Bot commands",
"봇 없이도 JSON·텍스트 → HWPX 변환과 자체 점검을 명령 한 줄로.": "JSON or text to HWPX, plus self-checks, in one command without the bot.",
"봇 토큰은 저장소에 없습니다.": "No bot token is in the repository.",
"봇 토큰은 저장소에 없습니다. .env는 .gitignore로 제외되어 있고, 예제 파일은 자리표시자입니다. 실제 생성 결과 두 건만 examples/에 남겼습니다. public 저장소입니다.": "No bot token is in the repository. <code>.env</code> is excluded by <code>.gitignore</code>, and the sample file holds placeholders. Only two real generated documents were kept, in <code>examples/</code>. This is a <b>public</b> repository.",
"사진·문서·음성·스티커를 텍스트 자리표시자로 남겨 원본 대화 흐름 유지.": "Photos, documents, voice notes and stickers stay as text placeholders so the conversation keeps its flow.",
"설계 자산": "Design asset",
"손상 문제 해결 기록": "Corruption post-mortem",
"송창기": "Changgi Song",
"송창기 · Archive": "Changgi Song · Archive",
"쇼케이스 v1.0.0 · 최종 갱신 2026-12-08": "Showcase v1.0.0 · last updated 2026-12-08",
"수집 종료 + HWPX 생성·전송": "End the capture, build and send the HWPX",
"수집 중지 없이 중간 파일": "An interim file without stopping the capture",
"수집분 삭제": "Delete what was collected",
"수집을 멈추지 않고 /export로 지금까지를 파일로. 긴 회의도 안전.": "/export writes everything so far without stopping the capture — safe even for a long meeting.",
"수집하고, 정리하고, 문서로": "Collect, tidy, document",
"시도": "Attempt",
"실행": "Run",
"실행 안내": "Run guide",
"여전히 손상": "Still corrupted",
"이 채팅 메시지 수집 시작": "Start collecting this chat",
"이 페이지는 docs/의 정적 쇼케이스입니다. 저장소를 클론한 뒤 위 03 / GET STARTED의 명령과 README.md 절차를 그대로 따르면 됩니다.": "This page is the static showcase in <code>docs/</code>. Clone the repository, then follow the commands under <b>03 / GET STARTED</b> above and the steps in <code>README.md</code>.",
"저장소 · 문서": "Repository · docs",
"제목·부제목·시간 표시·발신자 표시·날짜 그룹화를 /style로 즉시 조정.": "Title, subtitle, timestamps, sender labels and date grouping adjusted on the spot with /style.",
"제품군": "Product family",
"주요 섹션": "Main sections",
"줄 생성기": "Lines in the generator",
"중간 내보내기": "Export mid-way",
"직접 XML 작성": "Hand-written XML",
"채팅 수집": "Chat capture",
"첨부 자리 표시": "Attachment placeholders",
"출처 · 고지": "Sources · notices",
"텔레그램 대화를 한글(HWPX) 문서로": "Telegram conversations into Hangul (HWPX) documents",
"텔레그램에서 회의를 하고 끝나면 공문서 초안을 받는 흐름을 위한 봇입니다. /collect로 모으고 /stop으로 마치면 발신자·시간·날짜 그룹이 정리된 HWPX 파일이 채팅으로 돌아옵니다. 사진·문서·음성은 [사진], [문서: 파일명]으로 자리를 지킵니다.": "A bot for the flow where a meeting happens on Telegram and an official draft comes back when it ends. Gather with <b>/collect</b>, close with <b>/stop</b>, and an HWPX file with senders, times and date groups sorted returns to the chat. Photos, documents and voice notes keep their place as <code>[사진]</code> and <code>[문서: 파일명]</code>.",
"템플릿 복제 (ns 15개)": "Cloned template (15 namespaces)",
"포트폴리오": "Portfolio",
"표준": "Standard",
"한글 문서 출력": "Hangul document output",
"한글: 파일이 손상되었습니다": "Hangul: the file is corrupted",
"환영·명령 요약": "Welcome and command summary",
"회의는 텔레그램에서,": "Meet on Telegram,",
"회의는 텔레그램에서, 공문 초안은 HWPX로.": "Meet on Telegram,<br><span class=\"grad\">draft the official memo in HWPX</span>."
};
  var RULES = [];
  var TITLE_EN = "telegram-hwp-bot — Telegram conversations into Hangul (HWPX) documents";
  var META_EN = {"description": "A bot that collects Telegram personal and group conversations and turns them into Hancom Office Hangul (HWPX) documents, with python-hwpx generation and a JSON/text conversion CLI.", "og:title": "telegram-hwp-bot — Telegram conversations into Hangul (HWPX) documents", "og:description": "A bot that collects Telegram personal and group conversations and turns them into Hancom Office Hangul (HWPX) documents, with python-hwpx generation and a JSON/text conversion CLI.", "twitter:title": "telegram-hwp-bot — Telegram conversations into Hangul (HWPX) documents", "twitter:description": "A bot that collects Telegram personal and group conversations and turns them into Hancom Office Hangul (HWPX) documents, with python-hwpx generation and a JSON/text conversion CLI.", "og:image:alt": "telegram-hwp-bot — Telegram conversations into Hangul (HWPX) documents"};
  var SITE_CSS = "";

  var KO = /[\uac00-\ud7af]/;
  var KO_G = /[\uac00-\ud7af]/g;
  var script = document.currentScript || document.querySelector('script[src*="i18n.js"]');
  var ds = (script && script.dataset) || {};
  var theme = ds.theme || 'light';
  var slotSel = ds.slot || '';

  var params;
  try { params = new URLSearchParams(location.search); } catch (e) { params = null; }

  /* ── 접속 환경 자동 언어 (2026-12-08) ──────────────────────────────────────
     우선순위: ① ?lang=ko|en  ② KO|EN 을 직접 눌러 저장한 localStorage  ③ 자동 판별.
     시간대가 Asia/Seoul 이거나 브라우저 언어가 ko* 이면 한국어, 그 외(해외 시간대 +
     비한국어 브라우저)면 영어. 외부 네트워크 요청 없음 — Intl·localStorage 만 쓴다. */
  var LKEY = 'ls-lang:' + (location.pathname.split('/')[1] || 'root');
  var qLang = '', savedLang = '';
  try { qLang = String((params && params.get('lang')) || '').toLowerCase(); } catch (e) { qLang = ''; }
  try { savedLang = String(localStorage.getItem(LKEY) || '').toLowerCase(); } catch (e) { savedLang = ''; }

  function autoLang() {
    try {
      var tz = '';
      try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) { tz = ''; }
      var nl = ((navigator.languages && navigator.languages[0]) || navigator.language || '').toLowerCase();
      if (tz === 'Asia/Seoul' || nl.indexOf('ko') === 0) return 'ko';
    } catch (e) { /* noop */ }
    return 'en';
  }

  var LANG = (qLang === 'ko' || qLang === 'en') ? qLang
           : (savedLang === 'ko' || savedLang === 'en') ? savedLang
           : autoLang();
  var isEN = LANG === 'en';

  /* 자동으로 정한 언어도 주소에 반영한다 — 일부 앱 스크립트가 ?lang= 을 직접 읽어
     데이터 라벨·영문 스냅샷을 고르기 때문(예: regional-balance-finder·semi-dashboard).
     방문 기록을 늘리지 않도록 replaceState 로만 바꾼다. */
  if (!qLang) {
    try {
      var u0 = new URL(location.href);
      u0.searchParams.set('lang', LANG);
      history.replaceState(null, '', u0.pathname + (u0.search || '') + u0.hash);
    } catch (e) { /* noop */ }
  }

  /* KO|EN 을 직접 누르면 그 선택을 저장한다 — 해외에서도 한국어로 고정되고 다음 방문에도 유지된다 */
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('.ls a[lang], #lang-switch a[lang]') : null;
    if (!a) return;
    var v = String(a.getAttribute('hreflang') || a.getAttribute('lang') || '').toLowerCase();
    if (v !== 'ko' && v !== 'en') return;
    try { localStorage.setItem(LKEY, v); } catch (e) { /* noop */ }
  }, true);

  function norm(s) { return String(s == null ? '' : s).replace(/\s+/g, ' ').trim(); }

  function lookup(s) {
    var k = norm(s);
    if (!k || !KO.test(k)) return null;
    return Object.prototype.hasOwnProperty.call(DICT, k) ? DICT[k] : null;
  }

  /* Dynamic strings (counts, dates, numbers) — an ordered rule list per site. */
  /* 억원 → KRW with a readable magnitude (437억원 → KRW 43.7bn, 74,000억원 → KRW 7.4tn). */
  function eok(n) {
    if (!isFinite(n)) return null;
    var v, u;
    if (n >= 10000) { v = n / 10000; u = 'tn'; }
    else if (n >= 10) { v = n / 10; u = 'bn'; }
    else { v = n * 100; u = 'm'; }
    var d = v >= 100 ? 0 : 1;
    return 'KRW ' + v.toFixed(d).replace(/\.0$/, '') + u;
  }

  function ruleify(s) {
    if (!KO.test(s)) return null;
    var out = s;
    for (var i = 0; i < RULES.length; i++) {
      var r = RULES[i], fmt = r[3] || '';
      try {
        if (fmt === 'eok') {
          out = out.replace(new RegExp(r[0], r[1] || 'g'), function (m, g1) {
            var t = eok(parseFloat(String(g1).replace(/,/g, '')));
            return t == null ? m : t;
          });
        } else {
          out = out.replace(new RegExp(r[0], r[1] || 'g'), r[2]);
        }
      } catch (e) { /* noop */ }
    }
    /* Accept a partial rule pass when most of the Korean is gone — the echo of a
       user's own query (?q=진료기록부) legitimately stays in Korean. */
    if (out === s) return null;
    var before = (s.match(KO_G) || []).length, after = (out.match(KO_G) || []).length;
    return !after || after <= before * 0.4 ? out : null;
  }

  var ATTRS = ['placeholder', 'aria-label', 'title', 'alt', 'aria-description'];

  function applyAttrs(root) {
    var els = root.querySelectorAll('[placeholder],[aria-label],[title],[alt],[aria-description]');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      for (var j = 0; j < ATTRS.length; j++) {
        var a = ATTRS[j], v = el.getAttribute(a);
        if (!v || !KO.test(v)) continue;
        var t = lookup(v) || ruleify(v);
        if (t != null) el.setAttribute(a, t);
      }
    }
  }

  /* A text node inside <pre>/<code> can hold several lines; translate line by line so the
     terminal layout and its indentation survive. */
  function applyLines(n) {
    var raw = n.nodeValue;
    if (raw.indexOf('\n') < 0) return null;
    var lines = raw.split('\n'), hit = false;
    for (var i = 0; i < lines.length; i++) {
      var m = lines[i].match(/^(\s*)([\s\S]*?)(\s*)$/);
      if (!m || !KO.test(m[2])) continue;
      var t = lookup(m[2]) || ruleify(m[2]);
      if (t != null) { lines[i] = m[1] + t + m[3]; hit = true; }
    }
    return hit ? lines.join('\n') : null;
  }

  function applyTextNodes(root) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var jobs = [], n, t, r;
    while ((n = walker.nextNode())) {
      if (!n.nodeValue || !KO.test(n.nodeValue)) continue;
      t = lookup(n.nodeValue);
      if (t != null) { jobs.push([n, t, 1]); continue; }
      var pl = applyLines(n);
      if (pl != null) { jobs.push([n, pl, 0]); continue; }
      r = ruleify(n.nodeValue);
      if (r != null) jobs.push([n, r, 0]);
    }
    for (var i = 0; i < jobs.length; i++) {
      if (!jobs[i][2]) { jobs[i][0].nodeValue = jobs[i][1]; continue; }
      var raw = jobs[i][0].nodeValue;
      var lead = (raw.match(/^\s*/) || [''])[0];
      var trail = (raw.match(/\s*$/) || [''])[0];
      jobs[i][0].nodeValue = lead + jobs[i][1] + trail;
    }
  }

  /* Block pass: a sentence split by inline markup (<b>, <br>, <em>) is matched whole.
     Interactive or media descendants are never replaced unless the EN edition carries
     its own <a> markup, so links, buttons, images and players keep working. */
  var BLOCK_SEL = 'h1,h2,h3,h4,h5,h6,p,li,td,th,summary,figcaption,dt,dd,blockquote,caption,label,div,strong,em,b,small';
  var GUARD = 'a,button,input,select,textarea,img,svg,video,iframe,audio,[role="button"],[onclick]';

  function applyBlocks(root) {
    var els = root.querySelectorAll(BLOCK_SEL);
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (!el.children.length) continue;
      if (!KO.test(el.textContent)) continue;
      var t = lookup(el.innerText) || lookup(el.textContent);
      if (t == null) continue;
      if (el.querySelector(GUARD) && t.indexOf('<a ') === -1 && t.indexOf('<button') === -1) continue;
      el.innerHTML = t;
    }
  }

  function setMeta() {
    if (!isEN) return;
    if (TITLE_EN && document.title !== TITLE_EN) document.title = TITLE_EN;
    for (var k in META_EN) {
      if (!Object.prototype.hasOwnProperty.call(META_EN, k)) continue;
      var el = document.querySelector('meta[name="' + k + '"],meta[property="' + k + '"]');
      if (el) el.setAttribute('content', META_EN[k]);
    }
  }

  function applyAll() {
    applyBlocks(document.body);
    applyTextNodes(document.body);
    applyAttrs(document.body);
    setMeta();
    document.documentElement.lang = 'en';
    document.documentElement.setAttribute('data-lang', 'en');
  }

  /* ── KO/EN control — header slot, fixed pill as fallback ─────────────────── */
  var CSS = '' +
    '.ls{--ls-line:rgba(127,127,127,.42);--ls-hover:rgba(127,127,127,.14);--ls-on:rgba(127,127,127,.20);' +
    '--ls-ink:#0f172a;color:var(--ls-ink);' +
    'display:inline-flex;align-items:center;gap:0;flex:0 0 auto;padding:2px;border:1px solid var(--ls-line);' +
    'border-radius:999px;font:800 12px/1 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;' +
    'letter-spacing:.04em;vertical-align:middle}' +
    '.ls[data-ink="light"]{--ls-ink:#f5f7fa;--ls-line:rgba(255,255,255,.30);--ls-hover:rgba(255,255,255,.12);--ls-on:rgba(255,255,255,.18)}' +
    '.ls a{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;padding:0 10px;' +
    'border-radius:999px;color:var(--ls-ink);text-decoration:none;transition:background-color .18s,color .18s}' +
    '.ls a:hover{background:var(--ls-hover)}' +
    '.ls a:focus-visible{outline:2px solid currentColor;outline-offset:2px}' +
    '.ls a[aria-current="true"]{background:var(--ls-on);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:2px}' +
    '.ls-sep{width:1px;height:14px;background:var(--ls-line)}' +
    '.ls .ls-d{display:contents}' +
    '.ls .ls-m{display:none}' +
    '@media (max-width:640px){.ls .ls-d{display:none}.ls .ls-m{display:inline-flex}}' +
    '#ls-fixed{position:fixed;left:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:2147483000;' +
    'background:rgba(18,22,30,.86);color:#f8fafc;--ls-ink:#f8fafc;--ls-line:rgba(255,255,255,.32);' +
    '--ls-hover:rgba(255,255,255,.14);--ls-on:rgba(255,255,255,.22);' +
    '-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:0 6px 22px rgba(0,0,0,.28)}' +
    '#ls-fixed[data-inv="1"]{background:rgba(255,255,255,.92);color:#0f172a;--ls-ink:#0f172a;' +
    '--ls-line:rgba(15,23,42,.18);--ls-hover:rgba(15,23,42,.06);--ls-on:rgba(15,23,42,.12)}' +
    '@media print{.ls,#ls-fixed{display:none}}';

  function hrefFor(lang) {
    var u;
    try { u = new URL(location.href); } catch (e) { return lang === 'en' ? '?lang=en' : '?'; }
    /* KO 도 ?lang=ko 로 남긴다 — 해외 접속자가 링크를 복사·북마크해도 한국어로 고정된다 */
    u.searchParams.set('lang', lang === 'en' ? 'en' : 'ko');
    return u.pathname + (u.search || '') + u.hash;
  }

  function esc(s) { return String(s).replace(/"/g, '%22').replace(/</g, '%3C'); }

  function buildSwitch() {
    if (document.getElementById('ls-fixed') || document.querySelector('.ls')) return;
    var st = document.createElement('style');
    st.textContent = CSS + SITE_CSS;
    document.head.appendChild(st);

    var box = document.createElement('div');
    box.className = 'ls';
    box.setAttribute('data-ink', ds.ink || 'dark');
    box.setAttribute('role', 'group');
    box.setAttribute('aria-label', isEN ? 'Language' : 'Language / 언어');
    box.innerHTML =
      '<span class="ls-d">' +
      '<a href="' + esc(hrefFor('ko')) + '" lang="ko" hreflang="ko"' + (isEN ? '' : ' aria-current="true"') + '>KO</a>' +
      '<span class="ls-sep" aria-hidden="true"></span>' +
      '<a href="' + esc(hrefFor('en')) + '" lang="en" hreflang="en"' + (isEN ? ' aria-current="true"' : '') + '>EN</a>' +
      '</span>' +
      '<a class="ls-m" href="' + esc(hrefFor(isEN ? 'ko' : 'en')) + '" lang="' + (isEN ? 'ko' : 'en') + '"' +
      ' hreflang="' + (isEN ? 'ko' : 'en') + '" aria-label="' + (isEN ? 'View in Korean' : 'View in English') + '">' +
      (isEN ? 'KO' : 'EN') + '</a>';

    var host = null;
    if (slotSel) {
      try { host = document.querySelector(slotSel); } catch (e) { host = null; }
    }
    if (host) {
      host.appendChild(box);
    } else {
      box.id = 'ls-fixed';
      document.body.appendChild(box);
    }
  }

  function start() {
    if (isEN) applyAll();
    buildSwitch();
    if (!isEN) return;
    // dynamic content (React views, hub-nav, tab panels) — re-apply as it appears
    var pending = false;
    var obs = new MutationObserver(function () {
      if (pending) return;
      pending = true;
      setTimeout(function () { pending = false; applyAll(); }, 60);
    });
    obs.observe(document.body, { childList: true, subtree: true, characterData: true });
  }

  function boot() {
    var delay = Number(ds.delay || 0);
    if (ds.when === 'load') setTimeout(start, delay || 150);
    else start();
  }
  if (document.readyState === 'complete') boot();
  else if (ds.when === 'load') window.addEventListener('load', boot);
  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
