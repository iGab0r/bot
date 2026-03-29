import telebot
from botlogic import gen_pass
from botlogic import gen_emodji
from botlogic import flip_coin
from botlogic import get_class
import os
import random
import requests


# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8343240162:AAETO7UKL-miM5rcfTqaWy0dQrFdd_vKbw4")
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот телебот. Напиши /help,чтобы увидеть команды")
    
@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")
    
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "\U0001F4D2/pass - сгенерировать пароль,"
                          "/coin - подбросить монетку,"
                          "/emodji - случайный емодзи,"
                          "/mem - мем,"
                          "/duck - утки,"
                          "/cube - бросить кубик\U0001F3B2")
    

    
@bot.message_handler(commands=['pass'])
def send_password(message):
    password = gen_pass(15)  # Устанавливаем длину пароля, например, 10 символов
    bot.reply_to(message, f"Вот твой сгенерированный пароль \U0001F512 : {password}")  

@bot.message_handler(commands=['emodji'])
def send_emodji(message):
    emodji = gen_emodji()
    bot.reply_to(message, f"Вот эмоджи': {emodji}")

@bot.message_handler(commands=['coin'])
def send_coin(message):
    coin = flip_coin()
    bot.reply_to(message, f"Монетка выпала так: {coin}\U0001F48E")

@bot.message_handler(commands=['mem'])
def send_mem(message):
    img_name = random.choice(os.listdir("images"))
    with open(f'images/{img_name}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  


@bot.message_handler(commands=['ecology'])
def send_eco(message):
    img_name = random.choice(os.listdir("eco"))
    with open(f'eco/{img_name}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  

def get_duck_image_url():    
        url = 'https://random-d.uk/api/random'
        res = requests.get(url)
        data = res.json()
        return data['url']
    
    
@bot.message_handler(commands=['duck'])
def duck(message):
        
        image_url = get_duck_image_url()
        bot.reply_to(message, image_url )

#cube
@bot.message_handler(commands=['cube'])
def send_cube(message):
    roll = random.randint(1, 6)
    bot.reply_to(message, f"на кубике выпало: {roll}\U0001F3B2")



    
         








    
    
    
    




@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

@bot.message_handler(content_types=['photo'])
def send_photo(message):
    if not message.photo:
        return bot.send_handler(message.chat.id,"фото не загрузилось")
    
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    
    result = get_class(model_path='./keras_model.h5',labels_path="./labels.txt", image_path=file_name)
    return bot.send_handler(message.chat.id, result )





    
bot.polling()