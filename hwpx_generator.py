"""
HWPX 파일 생성기 (python-hwpx 라이브러리 기반)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
python-hwpx 라이브러리를 사용하여 한글(한컴오피스)이
확실히 인식하는 HWPX 파일을 생성합니다.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
import os
from datetime import datetime
from typing import List, Optional
from dataclasses import dataclass

from hwpx import HwpxDocument


@dataclass
class TelegramMessage:
    sender: str
    text: str
    timestamp: datetime
    chat_title: str = ""
    message_id: int = 0
    reply_to: Optional[str] = None
    media_type: Optional[str] = None


@dataclass
class DocumentStyle:
    title: str = "텔레그램 메시지 기록"
    subtitle: str = ""
    author: str = "Telegram HWP Bot"
    show_timestamp: bool = True
    show_sender: bool = True
    group_by_date: bool = True


class HWPXGenerator:
    """python-hwpx 기반 HWPX 생성기"""

    def __init__(self, style: Optional[DocumentStyle] = None):
        self.style = style or DocumentStyle()

    def generate(self, messages: List[TelegramMessage], output_path: str) -> str:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        doc = HwpxDocument.new()

        # ▸ 제목
        doc.add_paragraph(self.style.title)

        # ▸ 부제목
        if self.style.subtitle:
            doc.add_paragraph(self.style.subtitle)

        # ▸ 생성 시간
        now_str = datetime.now().strftime("%Y년 %m월 %d일 %H:%M 생성")
        doc.add_paragraph(now_str)
        doc.add_paragraph("")

        # ▸ 메시지 본문
        if not messages:
            doc.add_paragraph("(메시지가 없습니다)")
        elif self.style.group_by_date:
            grouped = _group_by_date(messages)
            for date_str, day_msgs in grouped.items():
                doc.add_paragraph(f"── {date_str} ──")
                doc.add_paragraph("")
                for msg in day_msgs:
                    self._add_message(doc, msg)
                doc.add_paragraph("")
        else:
            for msg in messages:
                self._add_message(doc, msg)

        # ▸ 요약
        doc.add_paragraph("")
        doc.add_paragraph(f"총 {len(messages)}개 메시지")

        # ▸ 저장
        doc.save_to_path(output_path)
        return output_path

    def _add_message(self, doc: HwpxDocument, msg: TelegramMessage):
        """메시지 한 개를 문단으로 추가"""
        # 발신자 + 시간
        header_parts = []
        if self.style.show_sender:
            header_parts.append(f"[{msg.sender}]")
        if self.style.show_timestamp:
            header_parts.append(msg.timestamp.strftime("%H:%M"))
        if header_parts:
            doc.add_paragraph(" ".join(header_parts))

        # 답장
        if msg.reply_to:
            doc.add_paragraph(f"  > {msg.reply_to}에 대한 답장")

        # 미디어
        if msg.media_type:
            labels = {
                "photo": "[사진]", "document": "[파일]",
                "video": "[동영상]", "voice": "[음성메시지]",
                "sticker": "[스티커]", "location": "[위치]",
                "contact": "[연락처]", "animation": "[GIF]",
                "poll": "[투표]"
            }
            doc.add_paragraph(
                f"  {labels.get(msg.media_type, f'[{msg.media_type}]')}")

        # 본문
        if msg.text:
            for line in msg.text.split("\n"):
                doc.add_paragraph(f"  {line}")

        doc.add_paragraph("")


def _group_by_date(messages):
    day_names = {"Mon": "월", "Tue": "화", "Wed": "수",
                 "Thu": "목", "Fri": "금", "Sat": "토", "Sun": "일"}
    grouped = {}
    for msg in messages:
        key = msg.timestamp.strftime("%Y년 %m월 %d일 (%a)")
        for en, ko in day_names.items():
            key = key.replace(en, ko)
        grouped.setdefault(key, []).append(msg)
    return grouped
