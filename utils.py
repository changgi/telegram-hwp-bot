"""
텔레그램 메시지 한글파일 변환 - 테스트 및 유틸리티
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. 테스트: 샘플 메시지로 HWPX 생성 확인
2. JSON 가져오기: 텔레그램 내보내기 JSON → HWPX 변환
3. TXT 가져오기: 일반 텍스트 파일 → HWPX 변환
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
import json
import os
import sys
from datetime import datetime, timedelta
from typing import List

from hwpx_generator import HWPXGenerator, TelegramMessage, DocumentStyle
from config import OUTPUT_DIR


# ============================================================
# 1. 테스트: 샘플 메시지로 HWPX 생성
# ============================================================
def test_generate():
    """샘플 메시지로 HWPX 파일 생성 테스트"""
    print("=" * 50)
    print("📝 HWPX 생성 테스트")
    print("=" * 50)

    base = datetime(2024, 3, 1, 9, 0, 0)
    messages = [
        TelegramMessage(
            sender="김철수",
            text="안녕하세요! 오늘 회의 안건 공유합니다.",
            timestamp=base,
            chat_title="프로젝트 팀",
        ),
        TelegramMessage(
            sender="이영희",
            text="네, 확인했습니다. 3번 안건에 대해 추가 자료 있습니다.",
            timestamp=base + timedelta(minutes=2),
            reply_to="김철수",
        ),
        TelegramMessage(
            sender="박지민",
            text="저도 참석 가능합니다.\n회의실은 어디로 할까요?",
            timestamp=base + timedelta(minutes=5),
            media_type="photo",
        ),
        TelegramMessage(
            sender="김철수",
            text="3층 대회의실로 예약했습니다.\n10시에 뵙겠습니다.",
            timestamp=base + timedelta(minutes=7),
        ),
        TelegramMessage(
            sender="이영희",
            text="👍 감사합니다!",
            timestamp=base + timedelta(minutes=8),
        ),
        # 다음 날 메시지
        TelegramMessage(
            sender="박지민",
            text="어제 회의 내용 정리했습니다.\n첨부파일 확인 부탁드립니다.",
            timestamp=base + timedelta(days=1, hours=1),
            media_type="document",
        ),
        TelegramMessage(
            sender="김철수",
            text="수고하셨습니다. 다음 주 금요일까지 각자 파트 완료해주세요.",
            timestamp=base + timedelta(days=1, hours=1, minutes=15),
        ),
        TelegramMessage(
            sender="[전달] 팀장님",
            text="전사 공지: 이번 주 금요일은 워크숍입니다.",
            timestamp=base + timedelta(days=1, hours=2),
        ),
    ]

    style = DocumentStyle(
        title="프로젝트 팀 회의 기록",
        subtitle="2024년 3월 정기 회의",
        author="텔레그램 한글파일 생성기",
    )

    generator = HWPXGenerator(style=style)
    filepath = os.path.join(OUTPUT_DIR, "test_output.hwpx")
    result = generator.generate(messages, filepath)

    print(f"✅ 파일 생성 완료: {result}")
    print(f"📏 파일 크기: {os.path.getsize(result):,} bytes")

    # HWPX 내부 구조 확인
    import zipfile
    with zipfile.ZipFile(result, "r") as zf:
        print(f"\n📂 HWPX 내부 구조:")
        for info in zf.infolist():
            print(f"   {info.filename} ({info.file_size:,} bytes)")

    print(f"\n🎉 테스트 성공!")
    return result


# ============================================================
# 2. JSON 가져오기: 텔레그램 내보내기 → HWPX
# ============================================================
def import_from_telegram_json(
    json_path: str,
    output_path: str = None,
    title: str = None,
) -> str:
    """
    텔레그램 데스크탑 내보내기 JSON 파일을 HWPX로 변환

    사용법:
        # 텔레그램 데스크탑 > 채팅 > ... > Export chat history > JSON
        python utils.py json path/to/result.json

    JSON 구조:
        {
            "name": "채팅 이름",
            "messages": [
                {
                    "from": "발신자",
                    "date": "2024-01-15T10:30:00",
                    "text": "메시지 내용" | [{"type":"text","text":"..."}],
                    "reply_to_message_id": 123,
                    "media_type": "photo",
                    ...
                }
            ]
        }
    """
    print(f"📂 JSON 파일 로드: {json_path}")

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    chat_name = data.get("name", "텔레그램 대화")
    raw_messages = data.get("messages", [])
    print(f"💬 채팅: {chat_name}, 메시지 수: {len(raw_messages)}개")

    messages: List[TelegramMessage] = []

    for raw in raw_messages:
        # 발신자
        sender = raw.get("from", raw.get("from_id", "알 수 없음"))
        if not sender:
            sender = "시스템"

        # 텍스트 (단순 문자열 또는 리스트)
        text_raw = raw.get("text", "")
        if isinstance(text_raw, list):
            text_parts = []
            for part in text_raw:
                if isinstance(part, str):
                    text_parts.append(part)
                elif isinstance(part, dict):
                    text_parts.append(part.get("text", ""))
            text = "".join(text_parts)
        else:
            text = str(text_raw)

        # 타임스탬프
        date_str = raw.get("date", "")
        try:
            timestamp = datetime.fromisoformat(date_str)
        except (ValueError, TypeError):
            timestamp = datetime.now()

        # 미디어 타입
        media_type = raw.get("media_type", None)
        if not media_type and raw.get("photo"):
            media_type = "photo"
        elif not media_type and raw.get("file"):
            media_type = "document"

        # 답장
        reply_to = None
        if raw.get("reply_to_message_id"):
            reply_to = str(raw["reply_to_message_id"])

        msg = TelegramMessage(
            sender=sender,
            text=text,
            timestamp=timestamp,
            chat_title=chat_name,
            message_id=raw.get("id", 0),
            reply_to=reply_to,
            media_type=media_type,
        )
        messages.append(msg)

    # 빈 메시지 제거 (서비스 메시지 등)
    messages = [m for m in messages if m.text or m.media_type]
    print(f"📝 유효 메시지: {len(messages)}개")

    # HWPX 생성
    style = DocumentStyle(
        title=title or f"{chat_name} 대화 기록",
        subtitle=f"총 {len(messages)}개 메시지",
    )

    if not output_path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(OUTPUT_DIR, f"telegram_import_{timestamp}.hwpx")

    generator = HWPXGenerator(style=style)
    result = generator.generate(messages, output_path)

    print(f"✅ HWPX 생성 완료: {result}")
    print(f"📏 파일 크기: {os.path.getsize(result):,} bytes")
    return result


# ============================================================
# 3. TXT 가져오기: 텍스트 파일 → HWPX
# ============================================================
def import_from_text(
    txt_path: str,
    output_path: str = None,
    title: str = None,
) -> str:
    """
    일반 텍스트 파일 (WhatsApp/카카오톡 내보내기 형식 포함)을 HWPX로 변환

    지원 형식:
        - [시간] 발신자: 메시지
        - 발신자, [날짜 시간] 메시지 (WhatsApp)
        - 날짜 시간, 발신자 : 메시지 (카카오톡)
    """
    import re

    print(f"📂 텍스트 파일 로드: {txt_path}")

    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    messages: List[TelegramMessage] = []

    # 패턴: [HH:MM] 발신자: 메시지
    pattern_bracket = re.compile(
        r"\[(\d{1,2}:\d{2}(?::\d{2})?)\]\s*(.+?):\s*(.*)"
    )
    # 패턴: YYYY-MM-DD HH:MM, 발신자 : 메시지 (카카오톡)
    pattern_kakao = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s+\d{1,2}:\d{2}),\s*(.+?)\s*:\s*(.*)"
    )
    # 패턴: MM/DD/YY, HH:MM - 발신자: 메시지 (WhatsApp)
    pattern_whatsapp = re.compile(
        r"(\d{1,2}/\d{1,2}/\d{2,4}),?\s*(\d{1,2}:\d{2})\s*-\s*(.+?):\s*(.*)"
    )

    for line in lines:
        line = line.strip()
        if not line:
            continue

        msg = None

        # 패턴 매칭 시도
        m = pattern_bracket.match(line)
        if m:
            time_str, sender, text = m.groups()
            try:
                ts = datetime.strptime(time_str, "%H:%M")
                ts = ts.replace(year=datetime.now().year,
                                month=datetime.now().month,
                                day=datetime.now().day)
            except ValueError:
                ts = datetime.now()
            msg = TelegramMessage(sender=sender.strip(), text=text, timestamp=ts)

        if not msg:
            m = pattern_kakao.match(line)
            if m:
                date_str, sender, text = m.groups()
                try:
                    ts = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
                except ValueError:
                    ts = datetime.now()
                msg = TelegramMessage(sender=sender.strip(), text=text, timestamp=ts)

        if not msg:
            m = pattern_whatsapp.match(line)
            if m:
                date_str, time_str, sender, text = m.groups()
                try:
                    ts = datetime.strptime(f"{date_str} {time_str}", "%m/%d/%y %H:%M")
                except ValueError:
                    ts = datetime.now()
                msg = TelegramMessage(sender=sender.strip(), text=text, timestamp=ts)

        if not msg:
            # 패턴 매칭 실패 → 이전 메시지의 연속으로 처리
            if messages:
                messages[-1].text += f"\n{line}"
            continue

        messages.append(msg)

    print(f"📝 파싱된 메시지: {len(messages)}개")

    if not messages:
        print("⚠️ 파싱된 메시지가 없습니다.")
        return ""

    # HWPX 생성
    basename = os.path.splitext(os.path.basename(txt_path))[0]
    style = DocumentStyle(
        title=title or f"{basename} 대화 기록",
        subtitle=f"총 {len(messages)}개 메시지",
    )

    if not output_path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(OUTPUT_DIR, f"text_import_{timestamp}.hwpx")

    generator = HWPXGenerator(style=style)
    result = generator.generate(messages, output_path)

    print(f"✅ HWPX 생성 완료: {result}")
    return result


# ============================================================
# CLI 인터페이스
# ============================================================
def print_usage():
    print(
        "\n사용법:\n"
        "  python utils.py test                      # 테스트 실행\n"
        "  python utils.py json <파일.json>           # 텔레그램 JSON 변환\n"
        "  python utils.py json <파일.json> <제목>    # 제목 지정\n"
        "  python utils.py txt <파일.txt>             # 텍스트 파일 변환\n"
        "  python utils.py txt <파일.txt> <제목>      # 제목 지정\n"
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "test":
        test_generate()

    elif command == "json":
        if len(sys.argv) < 3:
            print("❌ JSON 파일 경로를 지정해주세요.")
            print_usage()
            sys.exit(1)
        json_path = sys.argv[2]
        title = sys.argv[3] if len(sys.argv) > 3 else None
        import_from_telegram_json(json_path, title=title)

    elif command == "txt":
        if len(sys.argv) < 3:
            print("❌ 텍스트 파일 경로를 지정해주세요.")
            print_usage()
            sys.exit(1)
        txt_path = sys.argv[2]
        title = sys.argv[3] if len(sys.argv) > 3 else None
        import_from_text(txt_path, title=title)

    else:
        print(f"❌ 알 수 없는 명령: {command}")
        print_usage()
        sys.exit(1)
