# telegram-hwp-bot · 텔레그램 → 한글(HWPX) 생성기

> 🔗 **쇼케이스 사이트**: https://telegram-hwp-bot.archives.ai.kr/ · 저장소는 **public** 입니다.

텔레그램 대화(개인·그룹)를 **한컴오피스 한글 문서(HWPX)** 로 만들어 주는 봇입니다.
"회의를 텔레그램에서 하고, 끝나면 공문서 초안을 받는다"는 실무 흐름을 위한 도구입니다.

- **스택**: Python 3.10+ · python-telegram-bot 20+ · **python-hwpx(≥2.5)** · python-dotenv
- **구성**: `bot.py`(봇) · `hwpx_generator.py`(문서 생성) · `utils.py`(JSON/텍스트 일괄 변환 CLI) · `config.py`(설정)

---

## 출처 (세션)

- **Claude 웹세션**: 「텔레그램 메시지로 한글파일 생성기」 (`/chat/e9078d5d-c629-47c0-8d7f-b5a176418baa`, 2026-03-03~04, 12개 메시지)
- **추출 원본**: 세션 아티팩트 8개(`bot.py`·`config.py`·`utils.py`·`hwpx_generator.py`·`requirements.txt`·`README.md`·`.env.example`·`test_output.hwpx`) + 최종 라운드의 `python_hwpx_test.hwpx`
- 2026-12-06 레포화. 원본 코드는 수정 없이 그대로 두고 README·.gitignore·examples만 보강했습니다.

### 이 프로젝트의 진짜 자산 — "HWPX가 손상되는" 문제의 해결 기록

세션에서 세 번 실패한 끝에 방법을 찾았습니다. 같은 문제를 다시 겪지 않도록 그대로 남깁니다.

| 시도 | 방법 | 결과 |
|---|---|---|
| 1 | HWPX = ZIP+XML이라는 점을 이용해 직접 XML 작성 | 한글이 **"파일이 손상되었습니다"** |
| 2 | 템플릿 방식 — 네임스페이스 15개, `container.rdf`, `header.xml`(51KB)까지 원본 그대로 복제 | 여전히 손상 |
| 3 | **`python-hwpx`(≥2.5) 라이브러리 사용** | ✅ 정상적으로 열림 — 코드도 270줄 → 127줄로 감소 |

즉, OWPML 스펙을 손으로 맞추는 대신 검증된 라이브러리에 맡기는 것이 정답이었습니다.
현재 `hwpx_generator.py`는 3번 방식이며, `examples/`의 두 파일이 그 출력 실물입니다.

---

## 설치

```bash
pip install -r requirements.txt
cp .env.example .env
# .env → TELEGRAM_BOT_TOKEN=...  (BotFather에서 발급)
```

## 봇 사용법

```bash
python bot.py
```

| 명령 | 동작 |
|---|---|
| `/start` | 환영 메시지·명령 요약 |
| `/collect` | 이 채팅의 메시지 수집 시작 |
| `/stop` | 수집 종료 + HWPX 생성·전송 |
| `/export` | 수집을 멈추지 않고 중간 파일 생성 |
| `/style` | 문서 스타일 설정(제목·부제목·시간 표시·발신자 표시·날짜 그룹화). `/style 제목 부제목`처럼 한 번에 지정 가능 |
| `/status` | 수집 중 메시지 수·발신자별 상위 5명·경과 시간 |
| `/clear` | 수집분 삭제 |
| `/help` | 상세 안내 |

- 그룹 채팅에 봇을 초대한 뒤 `/collect` → 대화 → `/stop` 하면 멤버 발언이 모두 들어갑니다.
- 사진·문서·음성·스티커는 `[사진]`, `[문서: 파일명]` 형태로 표시됩니다.
- 결과물은 `output/telegram_{chat_id}_{YYYYMMDD_HHMMSS}.hwpx`(수집 종료) · `telegram_export_*.hwpx`(중간 내보내기).

## CLI 사용법 (봇 없이)

```bash
python utils.py test                 # HWPX 생성 자체 점검 → test_output.hwpx
python utils.py json result.json     # 텔레그램 내보내기 JSON → HWPX
python utils.py txt chat.txt         # "[HH:MM] 이름: 내용" 텍스트 → HWPX
```

## 구성

```
telegram-hwp-bot/
├── bot.py               # python-telegram-bot 핸들러·세션(채팅별) 관리
├── hwpx_generator.py    # HWPXGenerator — TelegramMessage/DocumentStyle → HWPX
├── utils.py             # CLI(테스트·JSON·텍스트 변환)
├── config.py            # 경로·문서 기본값(A4 여백, 맑은 고딕 10pt, 줄간격 160%)
├── requirements.txt
├── .env.example
└── examples/            # 실제 생성 결과 2건 (test_output.hwpx, python_hwpx_test.hwpx)
```

## 활용

- 텔레그램으로 진행한 회의·현장 보고를 그대로 **공문서 초안**으로 옮길 때
- 단체 채팅방의 의견 수렴 내용을 발신자·시간과 함께 문서로 남길 때
- 한글 CLI/스킬과 결합하면 "메신저로 초안 받기 → 한글에서 서식 다듬기" 흐름이 됩니다.

## 주의

- 수집 세션은 **메모리**에 있습니다. 봇을 재시작하면 수집분이 사라지므로 긴 회의는 `/export`로 중간 저장하세요.
- 봇 토큰은 절대 코드/레포에 넣지 마세요. `.env`는 `.gitignore`로 제외되어 있습니다.

— Soli Deo Gloria —
