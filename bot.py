import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ["BOT_TOKEN"]  # токен берём из переменной окружения

# ====== РЕЦЕПТЫ ======
# Чтобы добавить блюдо — просто скопируй блок и поменяй текст.
RECIPES = {
    "soups": {
        "title": "🍲 Супы",
        "dishes": {
            "borsch": {
                "name": "Борщ",
                "time": "1.5 часа",
                "ingredients": [
                    "Говядина на кости — 500 г",
                    "Свёкла — 2 шт",
                    "Капуста — 300 г",
                    "Картофель — 3 шт",
                    "Морковь, лук — по 1 шт",
                    "Томатная паста — 2 ст.л.",
                    "Чеснок, зелень, сметана",
                ],
                "steps": [
                    "Сварите бульон из мяса 1–1.5 часа, снимая пену.",
                    "Свёклу натрите, обжарьте с томатной пастой и уксусом.",
                    "Лук и морковь обжарьте отдельно.",
                    "В бульон добавьте картофель, через 10 минут — капусту.",
                    "Добавьте зажарку и свёклу, варите ещё 10 минут.",
                    "Добавьте чеснок и зелень, дайте настояться 15 минут.",
                ],
            },
            "chicken_soup": {
                "name": "Куриный суп",
                "time": "40 минут",
                "ingredients": [
                    "Курица — 500 г",
                    "Картофель — 3 шт",
                    "Морковь, лук — по 1 шт",
                    "Вермишель — 50 г",
                    "Соль, лавровый лист, зелень",
                ],
                "steps": [
                    "Курицу залейте 2.5 л воды и варите 25 минут.",
                    "Добавьте нарезанный картофель.",
                    "Лук и морковь обжарьте и добавьте в суп.",
                    "За 5 минут до конца всыпьте вермишель.",
                    "Посолите, добавьте лавровый лист и зелень.",
                ],
            },
        },
    },
    "main": {
        "title": "🍝 Основные блюда",
        "dishes": {
            "carbonara": {
                "name": "Паста карбонара",
                "time": "20 минут",
                "ingredients": [
                    "Спагетти — 200 г",
                    "Бекон или гуанчале — 100 г",
                    "Яичные желтки — 3 шт",
                    "Пармезан — 50 г",
                    "Чёрный перец, соль",
                ],
                "steps": [
                    "Отварите спагетти в солёной воде до аль денте.",
                    "Обжарьте бекон до хрустящей корочки.",
                    "Смешайте желтки с тёртым пармезаном и перцем.",
                    "Слейте пасту, оставив полстакана воды.",
                    "Смешайте пасту с беконом, снимите с огня и влейте яичную смесь, добавляя воду для кремовости.",
                ],
            },
            "pilaf": {
                "name": "Плов",
                "time": "1.5 часа",
                "ingredients": [
                    "Рис — 500 г",
                    "Баранина или говядина — 500 г",
                    "Морковь — 500 г",
                    "Лук — 2 шт",
                    "Чеснок — 1 головка",
                    "Масло, зира, барбарис, соль",
                ],
                "steps": [
                    "В казане разогрейте масло, обжарьте мясо до румяности.",
                    "Добавьте лук, затем морковь соломкой, жарьте 10 минут.",
                    "Добавьте специи, соль, залейте водой на 1 см выше мяса, варите 40 минут (зирвак).",
                    "Выложите промытый рис ровным слоем, залейте кипятком на 1 см выше риса.",
                    "Когда вода выпарится, соберите рис горкой, воткните чеснок, накройте крышкой.",
                    "Томите на минимальном огне 20 минут и дайте постоять 10 минут.",
                ],
            },
            "cutlets": {
                "name": "Котлеты",
                "time": "40 минут",
                "ingredients": [
                    "Фарш — 500 г",
                    "Лук — 1 шт",
                    "Хлеб — 2 куска",
                    "Молоко — 100 мл",
                    "Яйцо — 1 шт",
                    "Соль, перец",
                ],
                "steps": [
                    "Замочите хлеб в молоке.",
                    "Смешайте фарш, тёртый лук, хлеб, яйцо, соль и перец.",
                    "Вымесите и сформируйте котлеты.",
                    "Обжарьте на среднем огне по 5–6 минут с каждой стороны.",
                    "Накройте крышкой и доведите 5 минут на слабом огне.",
                ],
            },
        },
    },
    "breakfast": {
        "title": "🍳 Завтраки",
        "dishes": {
            "omelet": {
                "name": "Омлет",
                "time": "10 минут",
                "ingredients": ["Яйца — 3 шт", "Молоко — 50 мл", "Масло, соль", "Сыр по желанию"],
                "steps": [
                    "Взбейте яйца с молоком и солью.",
                    "Разогрейте сковороду с маслом.",
                    "Влейте смесь, готовьте под крышкой на слабом огне 5–7 минут.",
                    "По желанию посыпьте сыром.",
                ],
            },
            "pancakes": {
                "name": "Блины",
                "time": "30 минут",
                "ingredients": [
                    "Молоко — 500 мл",
                    "Яйца — 2 шт",
                    "Мука — 200 г",
                    "Сахар — 1 ст.л.",
                    "Масло — 2 ст.л.",
                    "Соль — щепотка",
                ],
                "steps": [
                    "Взбейте яйца с сахаром и солью.",
                    "Влейте молоко, постепенно всыпьте муку, размешайте без комков.",
                    "Добавьте масло и оставьте тесто на 15 минут.",
                    "Жарьте на горячей смазанной сковороде по 1–2 минуты с каждой стороны.",
                ],
            },
            "syrniki": {
                "name": "Сырники",
                "time": "25 минут",
                "ingredients": [
                    "Творог — 400 г",
                    "Яйцо — 1 шт",
                    "Мука — 4 ст.л.",
                    "Сахар — 2 ст.л.",
                    "Ванилин, масло для жарки",
                ],
                "steps": [
                    "Смешайте творог, яйцо, сахар и ванилин.",
                    "Добавьте муку, замесите густое тесто.",
                    "Сформируйте шайбы и обваляйте в муке.",
                    "Обжарьте на масле до золотистой корочки с двух сторон.",
                ],
            },
        },
    },
    "salads": {
        "title": "🥗 Салаты",
        "dishes": {
            "caesar": {
                "name": "Цезарь с курицей",
                "time": "25 минут",
                "ingredients": [
                    "Куриное филе — 300 г",
                    "Салат романо или айсберг",
                    "Сухарики — 50 г",
                    "Пармезан — 40 г",
                    "Соус цезарь",
                ],
                "steps": [
                    "Обжарьте курицу до готовности и нарежьте ломтиками.",
                    "Порвите салат руками в миску.",
                    "Добавьте курицу, сухарики и соус.",
                    "Посыпьте пармезаном и подавайте сразу.",
                ],
            },
            "olivier": {
                "name": "Оливье",
                "time": "40 минут",
                "ingredients": [
                    "Картофель — 3 шт",
                    "Морковь — 2 шт",
                    "Яйца — 4 шт",
                    "Колбаса — 300 г",
                    "Солёные огурцы — 3 шт",
                    "Горошек — 1 банка",
                    "Майонез",
                ],
                "steps": [
                    "Отварите картофель, морковь и яйца до готовности, остудите.",
                    "Нарежьте всё кубиками одного размера.",
                    "Добавьте горошек и майонез, посолите.",
                    "Охладите перед подачей.",
                ],
            },
        },
    },
    "desserts": {
        "title": "🍰 Десерты",
        "dishes": {
            "charlotte": {
                "name": "Шарлотка",
                "time": "1 час",
                "ingredients": [
                    "Яблоки — 4 шт",
                    "Яйца — 4 шт",
                    "Сахар — 1 стакан",
                    "Мука — 1 стакан",
                    "Корица",
                ],
                "steps": [
                    "Взбейте яйца с сахаром до пышной массы.",
                    "Аккуратно вмешайте муку.",
                    "Яблоки нарежьте, выложите в форму, посыпьте корицей.",
                    "Залейте тестом.",
                    "Выпекайте при 180°C около 40 минут.",
                ],
            },
        },
    },
}


# ====== КЛАВИАТУРЫ ======
def main_menu_kb():
    rows = [
        [InlineKeyboardButton(cat["title"], callback_data=f"cat|{key}")]
        for key, cat in RECIPES.items()
    ]
    return InlineKeyboardMarkup(rows)


def category_kb(cat_key):
    dishes = RECIPES[cat_key]["dishes"]
    buttons = [
        InlineKeyboardButton(d["name"], callback_data=f"dish|{cat_key}|{dk}")
        for dk, d in dishes.items()
    ]
    rows = [buttons[i : i + 2] for i in range(0, len(buttons), 2)]
    rows.append([InlineKeyboardButton("⬅️ Назад в меню", callback_data="menu")])
    return InlineKeyboardMarkup(rows)


def recipe_kb(cat_key):
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("⬅️ К блюдам", callback_data=f"cat|{cat_key}")],
            [InlineKeyboardButton("🏠 Главное меню", callback_data="menu")],
        ]
    )


def format_recipe(d):
    ingredients = "\n".join(f"• {i}" for i in d["ingredients"])
    steps = "\n".join(f"{n}. {s}" for n, s in enumerate(d["steps"], 1))
    return (
        f"<b>{d['name']}</b>\n"
        f"⏱ Время: {d['time']}\n\n"
        f"<b>🛒 Ингредиенты:</b>\n{ingredients}\n\n"
        f"<b>👩‍🍳 Приготовление:</b>\n{steps}\n\n"
        f"Приятного аппетита! 😋"
    )


# ====== ОБРАБОТЧИКИ ======
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я кулинарный бот.\nВыбери категорию:",
        reply_markup=main_menu_kb(),
    )


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    parts = query.data.split("|")
    action = parts[0]

    if action == "menu":
        await query.edit_message_text("Выбери категорию:", reply_markup=main_menu_kb())

    elif action == "cat":
        cat_key = parts[1]
        await query.edit_message_text(
            f"{RECIPES[cat_key]['title']}\nЧто будем готовить?",
            reply_markup=category_kb(cat_key),
        )

    elif action == "dish":
        _, cat_key, dish_key = parts
        dish = RECIPES[cat_key]["dishes"][dish_key]
        await query.edit_message_text(
            format_recipe(dish),
            parse_mode="HTML",
            reply_markup=recipe_kb(cat_key),
        )


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler(["start", "menu"], start))
    app.add_handler(CallbackQueryHandler(on_button))
    app.run_polling()


if __name__ == "__main__":
    main()
