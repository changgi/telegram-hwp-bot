"""
텔레그램 한글파일 생성기 - 설정 파일
"""
import os

# ============================================================
# 텔레그램 봇 설정
# ============================================================
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# ============================================================
# 파일 저장 설정
# ============================================================
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================
# 한글 문서 기본 설정
# ============================================================
HWP_SETTINGS = {
    "paper_width": 59528,       # A4 가로 (HWP 단위)
    "paper_height": 84188,      # A4 세로
    "margin_top": 5668,         # 상단 여백 20mm
    "margin_bottom": 4252,      # 하단 여백 15mm
    "margin_left": 5668,        # 좌측 여백 20mm
    "margin_right": 5668,       # 우측 여백 20mm
    "margin_header": 4252,
    "margin_footer": 4252,
    "default_font": "맑은 고딕",
    "default_font_size": 1000,  # 10pt
    "title_font_size": 1600,    # 16pt
    "subtitle_font_size": 1200, # 12pt
    "line_spacing": 160,        # 줄간격 160%
}

# ============================================================
# 메시지 수집 설정
# ============================================================
MAX_MESSAGES_PER_DOC = 500
MESSAGE_TIMEOUT_HOURS = 24
