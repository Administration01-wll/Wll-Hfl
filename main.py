import telebot
from telebot import types
import re

# Токен бота
TOKEN = '8853332126:AAGPfy0xWrAbbyb4SLhOXUAcj4M0xyBtzLY'
bot = telebot.TeleBot(TOKEN)

# ТВОЙ ЧИСЛОВОЙ TELEGRAM ID
ADMIN_ID = 6522383487

# Состояния пользователей
user_states = {}

# Текст главного меню
START_TEXT = (
    "🌟 Здравствуй, {name}! 🌟\n\n"
    "👾 Ты попал в бота-продавца GMP.\n"
    "⚡️ Здесь ты можешь быстро приобрести GMP по выгодному курсу!\n\n"
    "💎 Наши преимущества:\n"
    "• 🚀 Быстрая выдача\n"
    "• 💳 Удобные способы оплаты\n\n"
    "✨ Выбери что тебя интересует:"
)
# === КЛАВИАТУРЫ ===

def main_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    btn_buy = types.InlineKeyboardButton("💸 Купить GMP", callback_data="buy_gmp")
    btn_channel = types.InlineKeyboardButton("📢 Канал", callback_data="open_channel")
    btn_support = types.InlineKeyboardButton("🆘 Поддержка", callback_data="open_support")
    btn_reviews = types.InlineKeyboardButton("⭐ Отзывы", callback_data="open_reviews")
    btn_profile = types.InlineKeyboardButton("👤 Мой профиль", callback_data="open_profile")
    btn_info = types.InlineKeyboardButton("🌻 Информация о выводе", callback_data="info_withdraw")
    
    btn_privacy = types.InlineKeyboardButton(
        "🔐 Политика конфиденциальности", 
        url="https://telegra.ph/Politika-konfidencialnosti-06-21-31"
    )
    btn_terms = types.InlineKeyboardButton(
        "📜 Пользовательское соглашение", 
        url="https://telegra.ph/Polzovatelskoe-soglashenie-04-01-19"
    )
    
    markup.add(btn_buy)
    markup.add(btn_channel, btn_support)
    markup.add(btn_reviews, btn_profile)
    markup.add(btn_info)
    markup.add(btn_privacy)
    markup.add(btn_terms)
    
    return markup

def channel_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn_link = types.InlineKeyboardButton("📢 Перейти в канал", url="https://t.me/Kitaez_com")
    btn_back = types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
    markup.add(btn_link)
    markup.add(btn_back)
    return markup

def reviews_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn_link = types.InlineKeyboardButton("⭐ Посмотреть отзывы", url="https://t.me/OTZIVI_KRABIKA_TB")
    btn_back = types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
    markup.add(btn_link)
    markup.add(btn_back)
    return markup

def support_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn_link = types.InlineKeyboardButton("👤 Написать @KRABIK_TB", url="https://t.me/KRABIK_TB")
    btn_back = types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
    markup.add(btn_link)
    markup.add(btn_back)
    return markup

def profile_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn_orders = types.InlineKeyboardButton("📋 Все мои заказы", callback_data="my_orders_stub")
    btn_back = types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
    markup.add(btn_orders)
    markup.add(btn_back)
    return markup

def back_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn_back = types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
    markup.add(btn_back)
    return markup
  # === ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ===

def is_probable_amount(text):
    if not text or text.startswith('/'):
        return False
    txt = text.lower().replace(" ", "")
    cleaned = re.sub(r'[₽ррууббlluubbr]', '', txt)
    cleaned = cleaned.replace(',', '.')
    try:
        val = float(cleaned)
        return 50 <= val <= 50000
    except ValueError:
        return False
      # === ОБРАБОТКА НАЖАТИЙ НА КНОПКИ ===

@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    user_id = call.from_user.id
    name = call.from_user.first_name if call.from_user.first_name else "Пользователь"
    username = f"@{call.from_user.username}" if call.from_user.username else "Не установлен"
    
    if call.data == "back_to_main":
        bot.answer_callback_query(call.id)
        user_states[user_id] = None
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=START_TEXT.format(name=name),
            reply_markup=main_keyboard()
        )
        
    elif call.data == "open_channel":
        bot.answer_callback_query(call.id)
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="📢 Наш канал:",
            reply_markup=channel_keyboard()
        )
        
    elif call.data == "open_reviews":
        bot.answer_callback_query(call.id)
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="⭐ Отзывы наших клиентов:",
            reply_markup=reviews_keyboard()
        )
        
    elif call.data == "open_support":
        bot.answer_callback_query(call.id)
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="🧑‍💻 Поддержка:\n@KRABIK_TB",
            reply_markup=support_keyboard()
        )
      elif call.data in ["profile", "open_profile"]:
        bot.answer_callback_query(call.id)
        profile_text = (
            f"👤 МОЙ ПРОФИЛЬ\n"
            f"🆔 ID: {user_id}\n"
            f"📝 Имя: {name}\n"
            f"👤 Юзернейм: {username}\n\n"
            f"📊 СТАТИСТИКА ПОКУПОК\n"
            f"🛒 Всего заказов: 0\n"
            f"🎁 Получено GMP: 0"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=profile_text,
            reply_markup=profile_keyboard()
        )
        
    elif call.data == "info_withdraw":
        bot.answer_callback_query(call.id)
        withdraw_text = (
            "🌻 Время вывода GMP\n\n"
            "В среднем не превышает 5-10 минут, но если админ занят, время может увеличиться.\n"
            "За слишком большое ожидание вы получите бонус!\n\n"
            "🍄 Время активности админа (МСК):\n"
            "• Будние дни: 00:00 - 21:00\n"
            "• Выходные: 00:00 - 21:00\n\n"
            "Пожалуйста, будьте понимающими и спокойно ожидайте ваши GMP 💋"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=withdraw_text,
            reply_markup=back_keyboard()
        )
        
    elif call.data == "buy_gmp":
        bot.answer_callback_query(call.id)
        user_states[user_id] = "awaiting_rubles"
        calc_text = (
            "💳 <b>Для подсчёта GMP, отправьте сумму в рублях</b>\n"
            "✍️ <i>Напишите просто числом (например: 500)</i>\n\n"
            "💰 минимальная сумма 50₽\n"
            "💰 максимальная сумма 50000₽\n\n"
            "📈 курс:\n"
            "📊 до 499₽: 0.38₽ = 1 GMP\n"
            "📊 от 500₽: 0.37₽ = 1 GMP"
        )
        try:
            bot.delete_message(call.message.chat.id, call.message.message_id)
        except Exception:
            pass
            
        bot.send_message(
            call.message.chat.id,
            calc_text,
            reply_markup=back_keyboard(),
            parse_mode="HTML"
        )
      # Кнопка подтверждения оплаты
    elif call.data == "pay_confirm":
        state_data = user_states.get(user_id)
        
        # Если скриншот еще не отправлен
        if isinstance(state_data, dict) and state_data.get("file_id") is None:
            bot.answer_callback_query(
                call.id, 
                text="Отправьте пожалуйста скриншот с оплатой!", 
                show_alert=True
            )
            
        # Если скриншот уже успешно отправлен
        elif isinstance(state_data, dict) and state_data.get("file_id") is not None:
            bot.answer_callback_query(call.id)
            rub = state_data["rub"]
            gmp = state_data["gmp"]
            file_id = state_data["file_id"]
            is_photo = state_data["is_photo"]
            
            # Сбрасываем состояние
            user_states[user_id] = None
            
            try:
                admin_msg = (
                    f"🔔 <b>Новая оплата со скриншотом!</b>\n\n"
                    f"👤 Пользователь: {name}\n"
                    f"🆔 ID: <code>{user_id}</code>\n"
                    f"👤 Юзернейм: {username}\n\n"
                    f"💵 Сумма перевода: {rub}₽\n"
                    f"💎 GMP к выдаче: {gmp} GMP"
                )
                if is_photo:
                    bot.send_photo(ADMIN_ID, file_id, caption=admin_msg, parse_mode="HTML")
                else:
                    bot.send_document(ADMIN_ID, file_id, caption=admin_msg, parse_mode="HTML")
            except Exception as e:
                print(f"[!] Ошибка отправки админу: {e}")

            bot.send_message(
                call.message.chat.id,
                "⏳ Ваша заявка и скриншот успешно отправлены администратору на проверку. Пожалуйста, ожидайте зачисления!",
                reply_markup=back_keyboard()
            )
        else:
            bot.answer_callback_query(call.id, text="Сессия оплаты истекла. Нажмите «Купить GMP» заново.", show_alert=True)

    elif call.data == "my_orders_stub":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "📋 У вас пока нет совершенных заказов.")
      # === ОБРАБОТЧИК СКРИНШОТОВ (ФОТО И ФАЙЛОВ) ===

@bot.message_handler(content_types=['photo', 'document'])
def handle_screenshot(message):
    user_id = message.from_user.id
    state_data = user_states.get(user_id)
    
    # Проверяем, ждет ли бот скриншот
    if isinstance(state_data, dict) and state_data.get("state") == "awaiting_screenshot":
        if message.content_type == 'photo':
            file_id = message.photo[-1].file_id
            is_photo = True
        else:
            file_id = message.document.file_id
            is_photo = False
            
        # Сохраняем скриншот в состояние пользователя
        state_data["file_id"] = file_id
        state_data["is_photo"] = is_photo
        user_states[user_id] = state_data
        
        bot.reply_to(
            message,
            "📸 <b>Скриншот получен!</b>\n\n"
            "Теперь нажмите кнопку <b>«✅ Подтвердить оплату»</b> под сообщением с реквизитами выше, чтобы отправить чек админу.",
            parse_mode="HTML"
        )
      # === СТАБИЛЬНЫЙ ЕДИНЫЙ ПЕРЕХВАТЧИК СООБЩЕНИЙ ===

@bot.message_handler(content_types=['text'])
def handle_all_text(message):
    user_id = message.from_user.id
    
    if message.text.startswith('/start'):
        user_states[user_id] = None
        name = message.from_user.first_name if message.from_user.first_name else "Пользователь"
        bot.send_message(
            message.chat.id, 
            START_TEXT.format(name=name), 
            reply_markup=main_keyboard()
        )
        return

    state = user_states.get(user_id)
    
    # Срабатывает, если бот ждёт ввода суммы ИЛИ если текст похож на сумму
    if state == "awaiting_rubles" or is_probable_amount(message.text):
        
        # Очистка текста от лишних символов
        txt = message.text.lower().replace(" ", "")
        clean_text = re.sub(r'[₽ррууббlluubbr]', '', txt)
        clean_text = clean_text.replace(',', '.')

        try:
            rub_value = float(clean_text)
        except Exception:
            bot.send_message(
                message.chat.id, 
                "❌ Не удалось распознать сумму.\n"
                "Пожалуйста, напишите <b>просто число</b> (например: <code>540</code>).\n"
                "Нажмите кнопку «💸 Купить GMP» заново."
            )
            return

        if rub_value < 50 or rub_value > 50000:
            bot.send_message(
                message.chat.id, 
                "❌ Сумма должна быть в пределах от 50₽ до 50000₽.\n"
                "Нажмите кнопку «💸 Купить GMP» заново."
            )
            return

        # Расчет GMP по курсу
        rate = 0.38 if rub_value <= 499 else 0.37
        gmp_value = int(rub_value / rate)

        # Переводим в состояние ожидания скриншота, но кнопка подтверждения уже доступна
        user_states[user_id] = {
            "state": "awaiting_screenshot",
            "rub": int(rub_value),
            "gmp": gmp_value,
            "file_id": None,
            "is_photo": True
        }

        requisites_text = (
            f"💳 {int(rub_value)}₽ → {gmp_value} GMP\n\n"
            f"📋 РЕКВИЗИТЫ:\n"
            f"❗ Демид Андреевич П.\n"
            f"❗ ВТБ\n"
            f"❗ Будьте внимательны, при переводе на другой банк средства не возвращаю, GMP не выдаю\n\n"
            f"📱 Номер телефона:\n"
            f"+79142515945\n\n"
            f"💳 Номер карты:\n"
            f"2200249202954571\n\n"
            f"📸 <b>ЧТО ДЕЛАТЬ ДАЛЬШЕ:</b>\n"
            f"1. Сделайте перевод {int(rub_value)}₽ по реквизитам.\n"
            f"2. Сделайте скриншот чека оплаты.\n"
            f"3. <u><b>ОТПРАВЬТЕ СКРИНШОТ (фото) прямо в этот чат!</b></u>\n"
            f"4. Нажмите кнопку «✅ Подтвердить оплату» ниже."
        )

        # Кнопка подтверждения видна сразу! Но при нажатии без фото выдаст ошибку
        markup = types.InlineKeyboardMarkup()
        btn_confirm = types.InlineKeyboardButton("✅ Подтвердить оплату", callback_data="pay_confirm")
        btn_cancel = types.InlineKeyboardButton("❌ Отмена", callback_data="back_to_main")
        markup.add(btn_confirm)
        markup.add(btn_cancel)

        bot.send_message(message.chat.id, requisites_text, reply_markup=markup, parse_mode="HTML")


# Запуск бота
print("Бот успешно запущен в Termux!")
bot.infinity_polling()
