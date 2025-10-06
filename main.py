import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import Command

TOKEN = "8421571729:AAGVEZqWnwhAKYcO9VG7BLtScFFPGIy4-3Q"
ADMIN_ID = 244879647

bot = Bot(token=TOKEN)
dp = Dispatcher()

questions = [
    {"question": "1) Processor qanday manisti anlatadi?", "options": ["A) center playing unit", "B) Bas miy", "C) Central procesing unit", "D) graphics procesing unit"], "answer": 2},
    {"question": "2) Kampyuterdin en daslepki kerek qurilmalari?", "options": ["A) Monitor, mishka, klaviatura", "B) klaviatura, sistema blok, monitor", "C) qulaqshin, monitor sistema blok", "D) mishka, monitor, sistema blok"], "answer": 1},
    {"question": "3) kuler qanday wazipa atqaradi?", "options": ["A) cpu suwtiw sistemasi", "B) tiykargi yad", "C) elektr tamiynati", "D) CD ROM"], "answer": 0},
    {"question": "4) Operacion sistema ne ushin kerek?", "options": ["A) tiykargi yad isini atqaradi", "B) operativ yad", "C) procesor", "D) kampyuterdi paydalaniw ushin"], "answer": 3},
    {"question": "5) Kompyuterdin miy sipatinda basqaratugin qurilma ati?", "options": ["A) kuler", "B) cpu", "C) operacion sistema", "D) RAM"], "answer": 1},
]

user_data = {}


def get_question_keyboard(q_index: int):

    buttons = []
    for i, option in enumerate(questions[q_index]["options"]):
        buttons.append([InlineKeyboardButton(text=option, callback_data=f"ans:{q_index}:{i}")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("👋 Assalawma aleykum!\n\nBul bot hazirshe tek qana \nInformatika sabaginan test beredi\n\nIltimas, atinizdi jazib jiberin:")
    user_data[message.from_user.id] = {"awaiting_name": True}

@dp.message(Command("about"))
async def start_handler(message: types.Message):
    await message.answer("Bot haqqinda:\nMaxset:Sabaqliq Test ushin\njaratiwshi:Dinmuxan @bndbm2025\nqanday sabaq?:Informatika\nJaratiwshinin Informatikadan basqa sabaqlardi qosiw maxseti bar")
    user_data[message.from_user.id]

@dp.message()
async def name_handler(message: types.Message):
    user_id = message.from_user.id

    if user_id in user_data and user_data[user_id].get("awaiting_name"):
        user_data[user_id] = {"name": message.text, "score": 0, "q_index": 0}
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🚀 Baslaw", callback_data="start_test")]
        ])
        await message.answer(
            f"✅ Rahmet, {message.text}!\nEndi testi baslawiniz mumkin.",
            reply_markup=kb
        )


@dp.callback_query()
async def callback_handler(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    data = callback.data

    if data == "start_test":
        user_data[user_id]["score"] = 0
        user_data[user_id]["q_index"] = 0
        await callback.message.edit_text("Test 3 sekundan keyin baslanadi...")

        for i in [3, 2, 1]:
            await asyncio.sleep(1)
            await bot.send_message(callback.message.chat.id, f"{i}...")

        await bot.send_message(
            callback.message.chat.id,
            questions[0]["question"],
            reply_markup=get_question_keyboard(0)
        )
        return

    # Javob qaytarish
    if data.startswith("ans:"):
        parts = data.split(":")
        q_index = int(parts[1])
        chosen = int(parts[2])

        if chosen == questions[q_index]["answer"]:
            user_data[user_id]["score"] += 1

        user_data[user_id]["q_index"] += 1
        next_q = user_data[user_id]["q_index"]

        if next_q < len(questions):
            await callback.message.edit_text(
                questions[next_q]["question"],
                reply_markup=get_question_keyboard(next_q)
            )
        else:
            score = user_data[user_id]["score"]
            total = len(questions)
            name = user_data[user_id]["name"]

            await callback.message.edit_text(
                f"✅ Test tawsildi!\n\n{name}, sizdin natijeniz: {score}/{total}\n\neger jane testi qaytalap koriwdi qalasaniz\nchatin qasindagi menu tugmesi menen baslasaniz boladi"
            )


            result_text = f"📊 Test natijesi:\n👤 Ati: {name}\n📈 Ball: {score}/{total}"
            await bot.send_message(ADMIN_ID, result_text)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
