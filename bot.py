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


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я кулинарный бот.\nВыбери категорию:",
        reply_markup=main_menu_kb(),
    )


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_
