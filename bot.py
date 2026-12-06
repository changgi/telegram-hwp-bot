"""
텔레그램 한글파일 생성기 봇
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
기능:
  /start        - 봇 시작 및 안내
  /collect      - 메시지 수집 시작
  /stop         - 메시지 수집 종료 & HWPX 생성
  /style        - 문서 스타일 설정
  /export       - 수집된 메시지로 즉시 HWPX 생성
  /clear        - 수집된 메시지 초기화
  /status       - 현재 수집 상태 확인
  /help         - 도움말
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
import os
import logging
from datetime import datetime
from typing import Dict, List, Optional
from collections import defaultdict

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

from config import TELEGRAM_BOT_TOKEN, OUTPUT_DIR, MAX_MESSAGES_PER_DOC
from hwpx_generator import HWPXGenerator, TelegramMessage, DocumentStyle

# ============================================================
# 로깅 설정
# ============================================================
logging.basicConfig(
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("TelegramHWPBot")


# ============================================================
# 사용자 세션 관리
# ============================================================
class UserSession:
    """사용자별 세션 데이터"""

    def __init__(self):
        self.collecting: bool = False
        self.messages: List[TelegramMessage] = []
        self.style: DocumentStyle = DocumentStyle()
        self.started_at: Optional[datetime] = None
        self.chat_title: str = ""

    def reset(self):
        self.collecting = False
        self.messages.clear()
        self.started_at = None


# 사용자 세션 저장소
sessions: Dict[int, UserSession] = defaultdict(UserSession)


# ============================================================
# 명령어 핸들러
# ============================================================
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """봇 시작 - 환영 메시지"""
    user = update.effective_user
    text = (
        f"👋 안녕하세요, {user.first_name}님!\n\n"
        "📝 <b>텔레그램 한글파일 생성기</b>입니다.\n\n"
        "이 봇은 텔레그램 메시지를 수집하여\n"
        "한글(HWPX) 문서로 변환해 드립니다.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "🔹 /collect - 메시지 수집 시작\n"
        "🔹 /stop - 수집 종료 & 파일 생성\n"
        "🔹 /style - 문서 스타일 설정\n"
        "🔹 /status - 수집 상태 확인\n"
        "🔹 /help - 상세 도움말\n"
        "━━━━━━━━━━━━━━━━━━━━━\n\n"
        "💡 그룹 채팅에서도 사용 가능합니다!"
    )
    await update.message.reply_text(text, parse_mode="HTML")


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """도움말"""
    text = (
        "📖 <b>사용 가이드</b>\n\n"
        "<b>1️⃣ 기본 사용법</b>\n"
        "  • /collect 로 수집을 시작합니다\n"
        "  • 대화를 계속합니다 (모든 메시지 자동 수집)\n"
        "  • /stop 으로 수집을 종료하고 파일을 받습니다\n\n"
        "<b>2️⃣ 그룹 채팅에서</b>\n"
        "  • 그룹에 봇을 초대합니다\n"
        "  • /collect 로 수집 시작\n"
        "  • 그룹 멤버들의 메시지가 모두 수집됩니다\n"
        "  • /stop 으로 파일 생성\n\n"
        "<b>3️⃣ 문서 스타일</b>\n"
        "  • /style 로 제목, 부제목 등을 설정\n"
        "  • /style 제목 부제목 형식으로 바로 설정 가능\n\n"
        "<b>4️⃣ 기타 명령어</b>\n"
        "  • /export - 수집 중단 없이 중간 파일 생성\n"
        "  • /clear - 수집된 메시지 모두 삭제\n"
        "  • /status - 현재 수집 통계 확인\n\n"
        "<b>📌 지원 미디어</b>\n"
        "  사진, 동영상, 문서, 음성메시지, 스티커 등\n"
        "  미디어 유형이 문서에 표시됩니다.\n\n"
        "<b>📌 파일 형식</b>\n"
        "  HWPX (한컴오피스 한글 2014+)\n"
        "  한글과컴퓨터의 개방형 문서 포맷입니다."
    )
    await update.message.reply_text(text, parse_mode="HTML")


async def cmd_collect(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """메시지 수집 시작"""
    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if session.collecting:
        count = len(session.messages)
        await update.message.reply_text(
            f"⚠️ 이미 수집 중입니다! (현재 {count}개 메시지)\n\n"
            "수집을 종료하려면 /stop\n"
            "초기화하려면 /clear"
        )
        return

    session.collecting = True
    session.started_at = datetime.now()
    session.chat_title = update.effective_chat.title or "개인 대화"

    await update.message.reply_text(
        "✅ <b>메시지 수집을 시작합니다!</b>\n\n"
        "이제부터 이 채팅의 모든 메시지가 기록됩니다.\n"
        "수집을 종료하고 파일을 받으려면 /stop 을 입력하세요.\n\n"
        f"📋 채팅: {session.chat_title}\n"
        f"⏰ 시작: {session.started_at.strftime('%Y-%m-%d %H:%M')}",
        parse_mode="HTML",
    )


async def cmd_stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """수집 종료 및 HWPX 파일 생성"""
    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if not session.collecting and not session.messages:
        await update.message.reply_text(
            "❌ 수집 중인 메시지가 없습니다.\n/collect 로 수집을 시작하세요."
        )
        return

    session.collecting = False
    count = len(session.messages)

    if count == 0:
        await update.message.reply_text(
            "⚠️ 수집된 메시지가 없습니다.\n"
            "메시지가 수집된 후 다시 시도해주세요."
        )
        return

    # 진행 상태 알림
    status_msg = await update.message.reply_text(
        f"⏳ {count}개 메시지로 한글 파일을 생성 중..."
    )

    try:
        # HWPX 파일 생성
        generator = HWPXGenerator(style=session.style)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"telegram_{chat_id}_{timestamp}.hwpx"
        filepath = os.path.join(OUTPUT_DIR, filename)

        generator.generate(session.messages, filepath)

        # 파일 전송
        await status_msg.edit_text(f"✅ 파일 생성 완료! 전송 중...")

        with open(filepath, "rb") as f:
            await update.message.reply_document(
                document=f,
                filename=filename,
                caption=(
                    f"📄 <b>한글 문서 생성 완료</b>\n\n"
                    f"• 메시지 수: {count}개\n"
                    f"• 기간: {session.started_at.strftime('%m/%d %H:%M')} ~ "
                    f"{datetime.now().strftime('%m/%d %H:%M')}\n"
                    f"• 형식: HWPX (한컴오피스 한글)"
                ),
                parse_mode="HTML",
            )

        await status_msg.delete()
        logger.info(f"HWPX generated: {filename} ({count} messages)")

    except Exception as e:
        logger.error(f"HWPX generation failed: {e}", exc_info=True)
        await status_msg.edit_text(f"❌ 파일 생성 실패: {str(e)}")


async def cmd_export(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """수집 중단 없이 중간 파일 생성"""
    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if not session.messages:
        await update.message.reply_text("❌ 수집된 메시지가 없습니다.")
        return

    count = len(session.messages)
    status_msg = await update.message.reply_text(
        f"⏳ {count}개 메시지로 중간 파일 생성 중..."
    )

    try:
        generator = HWPXGenerator(style=session.style)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"telegram_export_{timestamp}.hwpx"
        filepath = os.path.join(OUTPUT_DIR, filename)

        generator.generate(session.messages, filepath)

        with open(filepath, "rb") as f:
            await update.message.reply_document(
                document=f,
                filename=filename,
                caption=f"📄 중간 내보내기 ({count}개 메시지)\n수집은 계속됩니다.",
                parse_mode="HTML",
            )

        await status_msg.delete()

    except Exception as e:
        await status_msg.edit_text(f"❌ 파일 생성 실패: {str(e)}")


async def cmd_style(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """문서 스타일 설정"""
    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    # 인자가 있으면 바로 설정
    if context.args:
        title = context.args[0] if len(context.args) >= 1 else session.style.title
        subtitle = " ".join(context.args[1:]) if len(context.args) >= 2 else ""
        session.style.title = title
        session.style.subtitle = subtitle
        await update.message.reply_text(
            f"✅ 스타일 설정 완료!\n\n"
            f"• 제목: {title}\n"
            f"• 부제목: {subtitle or '(없음)'}"
        )
        return

    # 인라인 키보드로 스타일 옵션 제공
    keyboard = [
        [InlineKeyboardButton("📝 제목 변경", callback_data="style_title")],
        [InlineKeyboardButton("📋 부제목 변경", callback_data="style_subtitle")],
        [
            InlineKeyboardButton(
                f"⏰ 시간 {'표시' if session.style.show_timestamp else '숨김'}",
                callback_data="style_toggle_time",
            ),
            InlineKeyboardButton(
                f"👤 발신자 {'표시' if session.style.show_sender else '숨김'}",
                callback_data="style_toggle_sender",
            ),
        ],
        [
            InlineKeyboardButton(
                f"📅 날짜 그룹 {'ON' if session.style.group_by_date else 'OFF'}",
                callback_data="style_toggle_group",
            ),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"⚙️ <b>현재 문서 스타일</b>\n\n"
        f"• 제목: {session.style.title}\n"
        f"• 부제목: {session.style.subtitle or '(없음)'}\n"
        f"• 시간 표시: {'✅' if session.style.show_timestamp else '❌'}\n"
        f"• 발신자 표시: {'✅' if session.style.show_sender else '❌'}\n"
        f"• 날짜별 그룹화: {'✅' if session.style.group_by_date else '❌'}\n\n"
        "변경할 항목을 선택하세요:",
        parse_mode="HTML",
        reply_markup=reply_markup,
    )


async def cmd_clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """수집된 메시지 초기화"""
    chat_id = update.effective_chat.id
    session = sessions[chat_id]
    count = len(session.messages)
    session.reset()

    await update.message.reply_text(
        f"🗑️ {count}개 메시지가 삭제되었습니다.\n"
        "/collect 로 새로운 수집을 시작할 수 있습니다."
    )


async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """수집 상태 확인"""
    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if not session.collecting and not session.messages:
        await update.message.reply_text(
            "📊 <b>상태</b>: 대기 중\n수집된 메시지가 없습니다.",
            parse_mode="HTML",
        )
        return

    # 발신자별 통계
    sender_counts: Dict[str, int] = defaultdict(int)
    for msg in session.messages:
        sender_counts[msg.sender] += 1

    top_senders = sorted(sender_counts.items(), key=lambda x: -x[1])[:5]
    sender_lines = "\n".join(
        f"  • {name}: {cnt}개" for name, cnt in top_senders
    )

    elapsed = ""
    if session.started_at:
        delta = datetime.now() - session.started_at
        hours, remainder = divmod(int(delta.total_seconds()), 3600)
        minutes = remainder // 60
        elapsed = f"{hours}시간 {minutes}분"

    status = "🟢 수집 중" if session.collecting else "🔴 수집 중지"

    await update.message.reply_text(
        f"📊 <b>수집 상태</b>\n\n"
        f"• 상태: {status}\n"
        f"• 메시지 수: {len(session.messages)}개\n"
        f"• 경과 시간: {elapsed or 'N/A'}\n"
        f"• 채팅: {session.chat_title}\n\n"
        f"<b>발신자 TOP 5</b>\n{sender_lines}",
        parse_mode="HTML",
    )


# ============================================================
# 콜백 쿼리 핸들러 (인라인 키보드)
# ============================================================
async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """인라인 키보드 콜백 처리"""
    query = update.callback_query
    await query.answer()

    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if query.data == "style_toggle_time":
        session.style.show_timestamp = not session.style.show_timestamp
        val = "표시" if session.style.show_timestamp else "숨김"
        await query.edit_message_text(f"⏰ 시간 표시: {val}")

    elif query.data == "style_toggle_sender":
        session.style.show_sender = not session.style.show_sender
        val = "표시" if session.style.show_sender else "숨김"
        await query.edit_message_text(f"👤 발신자 표시: {val}")

    elif query.data == "style_toggle_group":
        session.style.group_by_date = not session.style.group_by_date
        val = "ON" if session.style.group_by_date else "OFF"
        await query.edit_message_text(f"📅 날짜별 그룹화: {val}")

    elif query.data == "style_title":
        await query.edit_message_text(
            "📝 제목을 변경하려면 다음과 같이 입력하세요:\n"
            "/style 새로운제목\n\n"
            "예: /style 프로젝트회의록"
        )

    elif query.data == "style_subtitle":
        await query.edit_message_text(
            "📋 부제목을 변경하려면 다음과 같이 입력하세요:\n"
            "/style 제목 부제목\n\n"
            "예: /style 회의록 2024년3월_정기회의"
        )


# ============================================================
# 메시지 수집 핸들러
# ============================================================
async def collect_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """일반 메시지 수집"""
    if not update.message:
        return

    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if not session.collecting:
        return

    # 최대 메시지 수 확인
    if len(session.messages) >= MAX_MESSAGES_PER_DOC:
        session.collecting = False
        await update.message.reply_text(
            f"⚠️ 최대 메시지 수({MAX_MESSAGES_PER_DOC}개)에 도달하여 "
            "수집이 자동 종료되었습니다.\n/stop 으로 파일을 생성하세요."
        )
        return

    user = update.effective_user
    msg = update.message

    # 미디어 타입 감지
    media_type = None
    if msg.photo:
        media_type = "photo"
    elif msg.document:
        media_type = "document"
    elif msg.video:
        media_type = "video"
    elif msg.voice:
        media_type = "voice"
    elif msg.sticker:
        media_type = "sticker"
    elif msg.location:
        media_type = "location"
    elif msg.contact:
        media_type = "contact"
    elif msg.animation:
        media_type = "animation"
    elif msg.poll:
        media_type = "poll"

    # 답장 대상
    reply_to = None
    if msg.reply_to_message:
        reply_user = msg.reply_to_message.from_user
        if reply_user:
            reply_to = reply_user.first_name

    # 메시지 생성
    telegram_msg = TelegramMessage(
        sender=user.first_name + (f" {user.last_name}" if user.last_name else ""),
        text=msg.text or msg.caption or "",
        timestamp=msg.date or datetime.now(),
        chat_title=session.chat_title,
        message_id=msg.message_id,
        reply_to=reply_to,
        media_type=media_type,
    )

    session.messages.append(telegram_msg)


# ============================================================
# 전달된 메시지 처리
# ============================================================
async def collect_forwarded(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """전달된 메시지 수집 (원본 발신자 표시)"""
    if not update.message or not update.message.forward_date:
        return

    chat_id = update.effective_chat.id
    session = sessions[chat_id]

    if not session.collecting:
        return

    msg = update.message
    # 전달된 메시지의 원본 발신자
    if msg.forward_from:
        sender = msg.forward_from.first_name
    elif msg.forward_sender_name:
        sender = msg.forward_sender_name
    else:
        sender = "알 수 없음"

    telegram_msg = TelegramMessage(
        sender=f"[전달] {sender}",
        text=msg.text or msg.caption or "",
        timestamp=msg.forward_date,
        chat_title=session.chat_title,
        message_id=msg.message_id,
    )

    session.messages.append(telegram_msg)


# ============================================================
# 에러 핸들러
# ============================================================
async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    """전역 에러 처리"""
    logger.error("Exception while handling an update:", exc_info=context.error)

    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "⚠️ 오류가 발생했습니다. 잠시 후 다시 시도해주세요."
        )


# ============================================================
# 봇 실행
# ============================================================
def main():
    """봇 시작"""
    if TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("❌ 텔레그램 봇 토큰을 설정해주세요!")
        print("   config.py 또는 환경변수 TELEGRAM_BOT_TOKEN을 설정하세요.")
        print("   BotFather(@BotFather)에서 토큰을 발급받을 수 있습니다.")
        return

    logger.info("🤖 텔레그램 한글파일 생성기 봇 시작...")

    # 애플리케이션 생성
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # 명령어 핸들러 등록
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("collect", cmd_collect))
    app.add_handler(CommandHandler("stop", cmd_stop))
    app.add_handler(CommandHandler("export", cmd_export))
    app.add_handler(CommandHandler("style", cmd_style))
    app.add_handler(CommandHandler("clear", cmd_clear))
    app.add_handler(CommandHandler("status", cmd_status))

    # 콜백 쿼리 핸들러
    app.add_handler(CallbackQueryHandler(callback_handler))

    # 메시지 수집 핸들러 (전달 메시지 우선)
    app.add_handler(MessageHandler(
        filters.FORWARDED, collect_forwarded
    ))
    app.add_handler(MessageHandler(
        filters.ALL & ~filters.COMMAND & ~filters.FORWARDED,
        collect_message,
    ))

    # 에러 핸들러
    app.add_error_handler(error_handler)

    # 폴링 시작
    logger.info("✅ 봇이 시작되었습니다. Ctrl+C로 종료합니다.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
