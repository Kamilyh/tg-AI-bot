import telebot, random, os
    
    # Инициализация бота с использованием его токена
bot = telebot.TeleBot("8224862794:AAEL07ez-gOWknArk8Gbg7jDDlrPjOufQfw")

    # Обработчик команды '/start' и '/hello'
@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!, введи комманду /commands, что бы узнать все возможности')
    
@bot.message_handler(commands=['commands'])
def send_commands(message):
    bot.reply_to(message, f'Комманды:\nКомманды /start и /hello - знакомство\nКомманда /heh - повторет твои хехи\nКомманда /mem - отправляет рандомный мем\nКомманда /anmem - отправляет мем с животными\nПриятного пользования!\nКомманда /ecoproblems Хочет помочь тебе с эко-проблемами')
    
    # Обработчик команды '/heh'
@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)

@bot.message_handler(content_types=['photo'])
def send_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)  


@bot.message_handler(commands=['mem'])
def send_mem(message):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['anmem'])
def send_mem(message):
    animg_name = random.choice(os.listdir('animalimages'))
    with open(f'animalimages/{animg_name}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)

eco = 0
@bot.message_handler(commands=['ecoproblems'])
def send_ecoproblems(message):
    global eco
    bot.reply_to(message, 'Какие материалы ты хочешь узнать, сколько они разлагаются:\n/plastik\n/pakets\n/posledstvya')
    eco = 1

@bot.message_handler(commands=['plastik'])    
def send_plastik(message):
    global eco
    if eco == 0:
        bot.reply_to(message, 'Прости, пока не могу ответить тебе!')
    if eco == 1:
        bot.reply_to(message, 'Пластиковые бутылки разлагаются от 450 до 1000 лет')
    eco = 0
@bot.message_handler(commands=['pakets'])
def send_pakets(message):
    global eco
    if eco == 0:
        bot.reply_to(message, 'Прости, пока не могу ответить тебе!')
    if eco == 1:
        bot.reply_to(message, 'Полиэтиленовые пакеты разлагаются от 100 до 200 лет')
    eco = 0
@bot.message_handler(commands=['posledstvya'])
def send_posledstvya(message):
    global eco
    if eco == 0:
        bot.reply_to(message, 'Прости, пока не могу ответить тебе!')
    if eco == 1:
        bot.reply_to(message, 'Загрязнение пластиковыми бутылками и пакетами наносит серьезный вред окружающей среде, дикой природе и здоровью человека. Последствия включают загрязнение воды и почвы токсичными веществами, гибель животных из-за проглатывания или запутывания в пластике, а также образование микропластика, который проникает в пищевые цепи и может вызывать рак, диабет и другие заболевания у людей. Кроме того, производство пластика способствует изменению климата, а его сжигание загрязняет воздух вредными веществами.') 
    eco = 0
    # Запуск бота
bot.polling()