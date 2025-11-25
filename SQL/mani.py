import telebot
from telebot import types
import database

TOKEN = "8596315161:AAEwtHYWLoc7z4f7RTIikBfnpgpHn6hSuTQ"
bot = telebot.TeleBot(TOKEN)

#Часть с ботом
@bot.message_handler(commands=['start'])
def start(message):
    user = database.get_or_create_user(
        message.from_user.id,
        message.from_user.first_name
    )

    bot.send_message(message.chat.id,
                     f"Привет, {user[2]}! ✏️\n"
                     "Я бот для создания заметок.\n"
                     "Доступные команды:\n"
                     "/add — добавить заметку\n"
                     "/list — список заметок\n"
                     "/del — удалить заметку\n"
                     "/category_add - добавить категории заметок\n"
                     "/category_list - добавить в категорию заметок\n"
                     "/category_del - удалить категорию заметок\n")

@bot.message_handler(commands="category_add")
def category_add(message):
    bot.send_message(message.chat.id, "Отправьте текст категории: ")
    bot.register_next_step_handler(message, save_note)

@bot.message_handler(commands=['add'])
def add(message):
    bot.send_message(message.chat.id, "Отправьте текст заметки:")
    bot.register_next_step_handler(message, save_note)

def save_note(message):
    user = database.get_or_create_user(message.from_user.id, message.from_user.first_name)
    text = message.text

    database.add_note(user[0], text)
    bot.send_message(message.chat.id, "Заметка сохранена! ✔")

@bot.message_handler(commands=['list'])
def list_notes(message):
    user = database.get_or_create_user(message.from_user.id, message.from_user.first_name)
    notes = database.get_notes(user[0])

    if not notes:
        bot.send_message(message.chat.id, "У вас пока нет заметок.")
        return

    text = "Ваши заметки:\n\n"
    for note in notes:
        text += f"🆔 {note[0]} — {note[1]}\n🕒 {note[2]}\n\n"

    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['del'])
def del_note(message):
    bot.send_message(message.chat.id, "Введите ID заметки для удаления:")
    bot.register_next_step_handler(message, delete_by_id)

def delete_by_id(message):
    user = database.get_or_create_user(message.from_user.id, message.from_user.first_name)
    note_id = int(message.text)

    database.delete_note(note_id, user[0])
    bot.send_message(message.chat.id, "Заметка удалена! ❌")

bot.polling(none_stop=True)