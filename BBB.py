# spy_game_bot.py
# Установка: pip install pyTelegramBotAPI

import telebot
from telebot import types
import random
import string
import time
import threading

# ══════════════════════════════════════════════════════════════════
BOT_TOKEN = "8214295509:AAE0k5_4Yp7SuxJibRvBQer90x-eNagmewM"
bot = telebot.TeleBot(BOT_TOKEN, parse_mode=None)
# ══════════════════════════════════════════════════════════════════

# ─────────────────────────────────────────────
#  ТЕМЫ — RU
# ─────────────────────────────────────────────
THEMES_RU = {
    "🏖 Места": [
        "Пляж", "Аэропорт", "Больница", "Школа", "Супермаркет",
        "Ресторан", "Кинотеатр", "Библиотека", "Спортзал", "Зоопарк",
        "Цирк", "Банк", "Полицейский участок", "Отель", "Музей",
        "Парк аттракционов", "Космический корабль", "Подводная лодка",
        "Замок", "Пиратский корабль", "Арктическая станция",
        "Джунгли", "Пустыня", "Горнолыжный курорт", "Стадион",
        "Театр", "Тюрьма", "Яхта", "Фабрика", "Фермерское хозяйство",
        "Вулкан", "Нефтяная платформа", "Военная база", "Казино",
        "Аквапарк", "Боулинг", "Автосервис", "Автовокзал",
        "Железнодорожный вокзал", "Метро", "Маяк", "Шахта",
        "Атомная станция", "Телестудия", "Пожарная часть",
        "Кондитерская", "Пекарня", "Рыбный рынок", "Барбершоп",
        "Спа-салон", "Ветеринарная клиника",
    ],
    "🍔 Еда и напитки": [
        "Пицца", "Суши", "Бургер", "Борщ", "Паста",
        "Шашлык", "Блины", "Роллы", "Стейк", "Рамен",
        "Хот-дог", "Шаурма", "Мороженое", "Торт", "Шоколад",
        "Кофе", "Чай", "Лимонад", "Смузи", "Энергетик",
        "Вино", "Пиво", "Квас", "Компот", "Молочный коктейль",
        "Омлет", "Яичница", "Каша", "Пельмени", "Вареники",
        "Оливье", "Селёдка под шубой", "Холодец", "Жульен",
        "Крем-суп", "Тирамису", "Чизкейк", "Круассан", "Маффин",
    ],
    "📱 Электроника": [
        "Смартфон", "Ноутбук", "Планшет", "Умные часы", "Наушники",
        "Телевизор", "Игровая консоль", "Электронная книга", "Дрон",
        "Видеокарта", "Процессор", "Клавиатура", "Мышь", "Монитор",
        "Маршрутизатор", "Флешка", "Внешний жёсткий диск",
        "Фотоаппарат", "Видеокамера", "Проектор", "Акустика",
        "Электросамокат", "Робот-пылесос", "Умная колонка",
        "VR-шлем", "Фитнес-браслет", "Принтер", "Сканер",
        "Веб-камера", "Микрофон", "PowerBank",
    ],
    "🏠 Бытовая техника": [
        "Холодильник", "Стиральная машина", "Посудомоечная машина",
        "Микроволновка", "Пылесос", "Утюг", "Фен", "Блендер",
        "Мультиварка", "Кофемашина", "Тостер", "Электрочайник",
        "Духовка", "Кондиционер", "Обогреватель", "Вентилятор",
        "Хлебопечка", "Соковыжималка", "Морозильник", "Сушилка",
        "Пароварка", "Аэрогриль", "Вафельница", "Мясорубка",
        "Миксер", "Кухонный комбайн", "Электрогриль",
    ],
    "🎬 Известные актёры": [
        "Леонардо ДиКаприо", "Том Хэнкс", "Скарлетт Йоханссон",
        "Роберт Дауни мл.", "Мерил Стрип", "Брэд Питт",
        "Анджелина Джоли", "Джонни Депп", "Натали Портман",
        "Киану Ривз", "Уилл Смит", "Дензел Вашингтон",
        "Кейт Бланшетт", "Хоакин Феникс", "Марго Робби",
        "Тимоти Шаламе", "Зендея", "Том Холланд",
        "Крис Эванс", "Крис Хемсворт", "Галь Гадот",
        "Ченнинг Татум", "Джейсон Стэтхэм", "Дуэйн Джонсон",
        "Вин Дизель", "Кевин Харт", "Эдди Мёрфи",
        "Джим Керри", "Адам Сэндлер", "Сандра Буллок",
        "Юлия Пересильд", "Данила Козловский", "Сергей Безруков",
    ],
    "🎵 Известные музыканты": [
        "Майкл Джексон", "Мадонна", "Элтон Джон", "Адель",
        "Эд Ширан", "Тейлор Свифт", "Бейонсе", "Рианна",
        "Леди Гага", "Эминем", "Дрейк", "Кендрик Ламар",
        "The Beatles", "Queen", "Metallica", "AC/DC",
        "Нирвана", "Linkin Park", "Coldplay", "Radiohead",
        "Моргенштерн", "Тимати", "Баста", "Элджей",
        "Земфира", "Монеточка", "IC3PEAK", "Хаски",
        "Imagine Dragons", "Billie Eilish", "Post Malone",
    ],
    "⚽ Спорт": [
        "Футбол", "Баскетбол", "Теннис", "Волейбол", "Хоккей",
        "Бокс", "ММА", "Гимнастика", "Лёгкая атлетика", "Плавание",
        "Велоспорт", "Лыжи", "Биатлон", "Фигурное катание",
        "Шахматы", "Покер", "Дартс", "Боулинг", "Гольф",
        "Регби", "Американский футбол", "Бейсбол", "Крикет",
        "Сёрфинг", "Скейтбординг", "BMX", "Паркур",
        "Борьба", "Дзюдо", "Карате", "Тхэквондо",
    ],
    "🚗 Транспорт": [
        "Спортивный автомобиль", "Грузовик", "Мотоцикл", "Велосипед",
        "Самолёт", "Вертолёт", "Поезд", "Метро", "Трамвай",
        "Троллейбус", "Автобус", "Такси", "Яхта", "Катер",
        "Паром", "Круизный лайнер", "Подводная лодка",
        "Ракета", "Шаттл", "Дирижабль", "Воздушный шар",
        "Квадроцикл", "Снегоход", "Трактор", "Экскаватор",
        "Танк", "Броневик", "Скорая помощь", "Пожарная машина",
    ],
    "🐾 Животные": [
        "Лев", "Тигр", "Слон", "Жираф", "Зебра",
        "Горилла", "Шимпанзе", "Дельфин", "Кит", "Акула",
        "Крокодил", "Питон", "Орёл", "Пингвин", "Фламинго",
        "Панда", "Коала", "Кенгуру", "Ленивец", "Броненосец",
        "Волк", "Медведь", "Лиса", "Заяц", "Олень",
        "Лошадь", "Корова", "Свинья", "Овца", "Коза",
        "Кот", "Собака", "Попугай", "Хомяк", "Черепаха",
    ],
    "🎮 Видеоигры": [
        "Minecraft", "GTA V", "Fortnite", "Among Us", "Roblox",
        "FIFA", "Counter-Strike", "Dota 2", "League of Legends",
        "World of Warcraft", "The Witcher", "Cyberpunk 2077",
        "Red Dead Redemption", "Assassin's Creed", "Call of Duty",
        "Battlefield", "Overwatch", "Valorant", "Apex Legends",
        "PUBG", "Hollow Knight", "Celeste", "Undertale",
        "Portal", "Half-Life", "Doom", "Quake",
        "Super Mario", "Zelda", "Pokemon", "Sonic",
    ],
    "🌍 Страны и города": [
        "Россия", "США", "Китай", "Япония", "Германия",
        "Франция", "Италия", "Испания", "Бразилия", "Индия",
        "Австралия", "Канада", "Мексика", "Аргентина", "ЮАР",
        "Москва", "Нью-Йорк", "Лондон", "Париж", "Токио",
        "Дубай", "Рим", "Барселона", "Берлин", "Пекин",
        "Сидней", "Торонто", "Рио-де-Жанейро", "Мумбаи", "Каир",
    ],
    "🔬 Профессии": [
        "Врач", "Учитель", "Программист", "Дизайнер", "Юрист",
        "Полицейский", "Пожарный", "Военный", "Пилот", "Моряк",
        "Повар", "Официант", "Бармен", "Парикмахер", "Визажист",
        "Фотограф", "Журналист", "Актёр", "Певец", "Танцор",
        "Архитектор", "Инженер", "Строитель", "Электрик", "Сантехник",
        "Водитель", "Механик", "Фермер", "Рыбак", "Охотник",
        "Астронавт", "Учёный", "Психолог", "Стоматолог", "Хирург",
    ],
}

THEMES_EN = {
    "🏖 Places": [
        "Beach", "Airport", "Hospital", "School", "Supermarket",
        "Restaurant", "Cinema", "Library", "Gym", "Zoo",
        "Circus", "Bank", "Police Station", "Hotel", "Museum",
        "Amusement Park", "Spaceship", "Submarine",
        "Castle", "Pirate Ship", "Arctic Station",
        "Jungle", "Desert", "Ski Resort", "Stadium",
        "Theatre", "Prison", "Yacht", "Factory", "Farm",
        "Volcano", "Oil Platform", "Military Base", "Casino",
        "Water Park", "Bowling Alley", "Car Service", "Bus Station",
        "Railway Station", "Subway", "Lighthouse", "Mine",
        "Nuclear Plant", "TV Studio", "Fire Station",
        "Candy Shop", "Bakery", "Fish Market", "Barbershop",
        "Spa Salon", "Vet Clinic",
    ],
    "🍔 Food & Drinks": [
        "Pizza", "Sushi", "Burger", "Borscht", "Pasta",
        "BBQ", "Pancakes", "Rolls", "Steak", "Ramen",
        "Hot Dog", "Shawarma", "Ice Cream", "Cake", "Chocolate",
        "Coffee", "Tea", "Lemonade", "Smoothie", "Energy Drink",
        "Wine", "Beer", "Kvass", "Compote", "Milkshake",
        "Omelette", "Fried Eggs", "Porridge", "Dumplings",
        "Tiramisu", "Cheesecake", "Croissant", "Muffin",
    ],
    "📱 Electronics": [
        "Smartphone", "Laptop", "Tablet", "Smartwatch", "Headphones",
        "TV", "Gaming Console", "E-Reader", "Drone",
        "GPU", "CPU", "Keyboard", "Mouse", "Monitor",
        "Router", "USB Drive", "External HDD",
        "Camera", "Camcorder", "Projector", "Speaker",
        "Electric Scooter", "Robot Vacuum", "Smart Speaker",
        "VR Headset", "Fitness Tracker", "Printer", "Scanner",
        "Webcam", "Microphone", "PowerBank",
    ],
    "🏠 Home Appliances": [
        "Fridge", "Washing Machine", "Dishwasher",
        "Microwave", "Vacuum Cleaner", "Iron", "Hair Dryer", "Blender",
        "Slow Cooker", "Coffee Machine", "Toaster", "Electric Kettle",
        "Oven", "Air Conditioner", "Heater", "Fan",
        "Bread Maker", "Juicer", "Freezer", "Dryer",
        "Steamer", "Air Fryer", "Waffle Maker", "Meat Grinder",
        "Mixer", "Food Processor", "Electric Grill",
    ],
    "🎬 Famous Actors": [
        "Leonardo DiCaprio", "Tom Hanks", "Scarlett Johansson",
        "Robert Downey Jr.", "Meryl Streep", "Brad Pitt",
        "Angelina Jolie", "Johnny Depp", "Natalie Portman",
        "Keanu Reeves", "Will Smith", "Denzel Washington",
        "Cate Blanchett", "Joaquin Phoenix", "Margot Robbie",
        "Timothée Chalamet", "Zendaya", "Tom Holland",
        "Chris Evans", "Chris Hemsworth", "Gal Gadot",
        "Channing Tatum", "Jason Statham", "Dwayne Johnson",
        "Vin Diesel", "Kevin Hart", "Eddie Murphy",
        "Jim Carrey", "Adam Sandler", "Sandra Bullock",
    ],
    "🎵 Famous Musicians": [
        "Michael Jackson", "Madonna", "Elton John", "Adele",
        "Ed Sheeran", "Taylor Swift", "Beyonce", "Rihanna",
        "Lady Gaga", "Eminem", "Drake", "Kendrick Lamar",
        "The Beatles", "Queen", "Metallica", "AC/DC",
        "Nirvana", "Linkin Park", "Coldplay", "Radiohead",
        "Imagine Dragons", "Billie Eilish", "Post Malone",
    ],
    "⚽ Sports": [
        "Football", "Basketball", "Tennis", "Volleyball", "Hockey",
        "Boxing", "MMA", "Gymnastics", "Athletics", "Swimming",
        "Cycling", "Skiing", "Biathlon", "Figure Skating",
        "Chess", "Poker", "Darts", "Bowling", "Golf",
        "Rugby", "American Football", "Baseball", "Cricket",
        "Surfing", "Skateboarding", "BMX", "Parkour",
        "Wrestling", "Judo", "Karate", "Taekwondo",
    ],
    "🚗 Transport": [
        "Sports Car", "Truck", "Motorcycle", "Bicycle",
        "Airplane", "Helicopter", "Train", "Subway", "Tram",
        "Trolleybus", "Bus", "Taxi", "Yacht", "Boat",
        "Ferry", "Cruise Ship", "Submarine",
        "Rocket", "Shuttle", "Airship", "Hot Air Balloon",
        "ATV", "Snowmobile", "Tractor", "Excavator",
        "Tank", "Ambulance", "Fire Truck",
    ],
    "🐾 Animals": [
        "Lion", "Tiger", "Elephant", "Giraffe", "Zebra",
        "Gorilla", "Chimpanzee", "Dolphin", "Whale", "Shark",
        "Crocodile", "Python", "Eagle", "Penguin", "Flamingo",
        "Panda", "Koala", "Kangaroo", "Sloth", "Armadillo",
        "Wolf", "Bear", "Fox", "Rabbit", "Deer",
        "Horse", "Cow", "Pig", "Sheep", "Goat",
        "Cat", "Dog", "Parrot", "Hamster", "Turtle",
    ],
    "🎮 Video Games": [
        "Minecraft", "GTA V", "Fortnite", "Among Us", "Roblox",
        "FIFA", "Counter-Strike", "Dota 2", "League of Legends",
        "World of Warcraft", "The Witcher", "Cyberpunk 2077",
        "Red Dead Redemption", "Assassin's Creed", "Call of Duty",
        "Battlefield", "Overwatch", "Valorant", "Apex Legends",
        "PUBG", "Hollow Knight", "Celeste", "Undertale",
        "Portal", "Half-Life", "Doom", "Super Mario",
        "Zelda", "Pokemon", "Sonic",
    ],
    "🌍 Countries & Cities": [
        "Russia", "USA", "China", "Japan", "Germany",
        "France", "Italy", "Spain", "Brazil", "India",
        "Australia", "Canada", "Mexico", "Argentina", "South Africa",
        "Moscow", "New York", "London", "Paris", "Tokyo",
        "Dubai", "Rome", "Barcelona", "Berlin", "Beijing",
        "Sydney", "Toronto", "Rio de Janeiro", "Mumbai", "Cairo",
    ],
    "🔬 Professions": [
        "Doctor", "Teacher", "Programmer", "Designer", "Lawyer",
        "Police Officer", "Firefighter", "Soldier", "Pilot", "Sailor",
        "Cook", "Waiter", "Bartender", "Hairdresser", "Makeup Artist",
        "Photographer", "Journalist", "Actor", "Singer", "Dancer",
        "Architect", "Engineer", "Builder", "Electrician", "Plumber",
        "Driver", "Mechanic", "Farmer", "Fisherman", "Hunter",
        "Astronaut", "Scientist", "Psychologist", "Dentist", "Surgeon",
    ],
}

def get_all_themes(uid):
    lang = get_settings(uid).get("lang", "ru")
    d = THEMES_EN if lang == "en" else THEMES_RU
    all_t = []
    for lst in d.values():
        all_t.extend(lst)
    return all_t

def get_random_theme(uid):
    return random.choice(get_all_themes(uid))

# ─────────────────────────────────────────────
#  ТЕКСТЫ RU / EN
# ─────────────────────────────────────────────
T = {
    "ru": {
        "welcome":           "🕵️ *Добро пожаловать в «Угадай, кто шпион»!*\n\nВыберите режим:",
        "main_menu_title":   "🕵️ *Главное меню*\n\nВыберите режим:",
        "btn_online":        "🌐 Играть онлайн",
        "btn_solo":          "📱 Один телефон",
        "btn_support":       "💬 Поддержка",
        "btn_settings":      "⚙️ Настройки",
        "btn_back":          "🔙 Назад",
        "btn_main_menu":     "🏠 Главное меню",
        "support_text":      "💬 *Поддержка*\n\nПо вопросам: @YourSupportUsername\nEmail: support@example.com",
        # Настройки
        "settings_title":    "⚙️ *Настройки*",
        "btn_spy_count":     "🕵️ Шпионов: {n}  (изменить)",
        "btn_theme_mode":    "🗺 Тема: {m}  (изменить)",
        "btn_lang":          "🌍 Язык: Русский  (переключить)",
        "btn_nick_set":      "👤 Ник: {nick}  (изменить)",
        "btn_nick_none":     "👤 Установить ник",
        "theme_auto_label":  "Авто 🎲",
        "theme_manual_label":"Ручной ✏️",
        "spy_count_title":   "🕵️ *Выберите количество шпионов:*",
        "btn_spy_1":         "1️⃣ 1 шпион",
        "btn_spy_2":         "2️⃣ 2 шпиона",
        "btn_spy_3":         "3️⃣ 3 шпиона",
        "spy_saved":         "✅ Шпионов: {n}",
        "enter_theme":       "✏️ Введите тему для игры:",
        "theme_saved":       "✅ Тема сохранена: *{t}*",
        "theme_too_short":   "⚠️ Тема слишком короткая. Введите ещё раз:",
        "enter_nick_prompt": "👤 Введите ваш ник (3–15 символов):",
        "nick_bad":          "⚠️ Ник должен быть от 3 до 15 символов. Попробуйте ещё раз:",
        "nick_saved":        "✅ Ник сохранён: *{nick}*",
        "nick_required":     "⚠️ Сначала установите ник в *Настройках* (/start → Настройки).",
        # Одиночная
        "solo_title":        "📱 *Игра на одном телефоне*\n\nСколько игроков?",
        "solo_theme_q":      "👥 Игроков: *{n}*\n\nКак задать тему?",
        "btn_theme_auto":    "🎲 Авто-тема",
        "btn_theme_manual":  "✏️ Ввести тему",
        "enter_manual_theme":"✏️ Ведущий, введите тему (шпион её не увидит):",
        "solo_started":      "🎮 *Игра началась!*\n\n👥 Игроков: {p}\n🕵️ Шпионов: {s}\n\n📱 Передайте телефон *Игроку 1* и нажмите кнопку.",
        "btn_show_role":     "👁 Показать роль (Игрок {n})",
        "spy_role":          "🕵️ *Ты — ШПИОН!*\n\nПостарайся не раскрыться!",
        "citizen_role":      "😊 *Ты — обычный игрок*\n\n🗺 Тема: *{t}*",
        "role_note":         "\n\n_(Запомни и передай телефон)_",
        "btn_pass":          "➡️ Передать Игроку {n}",
        "btn_start_discuss": "🎮 Начать обсуждение!",
        "pass_phone":        "📱 Передайте телефон *Игроку {n}*\n\nИгрок {n}, нажми кнопку ниже.",
        "discuss_title":     "🎮 *Обсуждение!*\n\nЗадавайте вопросы и ищите шпиона.\nШпионов: *{s}*",
        "btn_reveal":        "🔍 Раскрыть шпионов",
        "btn_new_game":      "🔄 Новая игра",
        "btn_end_game":      "🏁 Завершить игру",
        "end_game_q":        "❓ *Завершить игру?*\n\nШпионы будут раскрыты.",
        "btn_yes_end":       "✅ Да, завершить",
        "btn_no_back":       "❌ Нет, продолжить",
        "reveal_text":       "🔍 *Результат!*\n\n🗺 Тема была: *{t}*\n\n🕵️ Шпион(ы): *{spies}*",
        # Онлайн
        "online_title":      "🌐 *Онлайн режим*\n\nВыберите действие:",
        "btn_create_private":"🔒 Создать приватную комнату",
        "btn_join_private":  "🔑 Войти по коду",
        "btn_create_public": "🌍 Создать открытую комнату",
        "btn_free_game":     "⚡ Свободная игра",
        "enter_code":        "🔑 Введите код комнаты (6 символов):",
        "room_created_private":"🏠 *Приватная комната создана!*\n\n🔑 Код: `{code}`\n\nПоделитесь кодом с друзьями.\n\n👥 Игроков: 1/8\n\n{lst}",
        "room_created_public": "🌍 *Открытая комната создана!*\n\nЛюбой может присоединиться без кода.\n\n👥 Игроков: 1/8\n\n{lst}",
        "btn_start_game":    "▶️ Начать игру",
        "btn_close_room":    "❌ Закрыть комнату",
        "btn_leave_room":    "🚪 Покинуть комнату",
        "joined_room":       "✅ Вы вошли в комнату!\n\n👥 Игроков: {n}/8\nОжидайте начала...\n\n{lst}",
        "player_joined":     "🆕 *{nick}* присоединился!\n\n👥 Игроков: {n}/8\n\n{lst}",
        "player_left":       "🚪 *{nick}* покинул комнату.\n\n👥 Игроков: {n}/8\n\n{lst}",
        "you_left":          "👋 Вы покинули комнату.",
        "room_closed":       "❌ Комната закрыта владельцем.",
        "room_not_found":    "❌ Комната не найдена. Проверьте код.",
        "room_started":      "⏳ Игра уже началась. Дождитесь следующего раунда.",
        "room_full":         "⚠️ Комната заполнена (максимум 8 игроков).",
        "already_in_room":   "ℹ️ Вы уже в этой комнате.",
        "no_open_rooms":     "😔 Нет доступных открытых комнат.\nСоздайте свою или подождите.",
        "free_joined":       "⚡ Вас добавили в комнату!\n\n👥 Игроков: {n}/8\nОжидайте начала...\n\n{lst}",
        "need_more":         "⚠️ Нужно минимум 3 игрока! Сейчас: {n}",
        "only_owner":        "⚠️ Только владелец может это сделать.",
        "already_in_other":  "⚠️ Вы уже в другой комнате. Сначала покиньте её.",
        # Роли онлайн
        "game_starting":     "🎮 *Игра начинается!*",
        "online_spy_role":   "🕵️ *Ты — ШПИОН!*\n\nТы не знаешь тему. Слушай и не раскрывайся!",
        "online_citizen_role":"😊 *Ты — обычный игрок*\n\n🗺 Тема: *{t}*\n\nНайди шпиона!",
        "btn_role_ok":       "✅ Роль получена",
        # Круги
        "round_start":       "🔄 *Круг {r} из 3*\n\n📋 Очерёдность:\n{order}\n\n✍️ Отвечает: *{nick}*",
        "your_turn":         "💬 *Ваш ход!* (Круг {r}/3)\n\nОпишите место/тему *одним предложением*.\nДругие игроки увидят ваш ответ.",
        "wait_turn":         "⏳ Сейчас отвечает: *{nick}*\nПодождите своей очереди...",
        "answer_sent":       "✅ Ответ отправлен! Ждите следующего хода.",
        "player_answered":   "💬 *{nick}*:\n_{text}_",
        "one_sentence_only": "⚠️ Только одно предложение! Без переносов строк.\nПопробуйте ещё раз:",
        "too_long":          "⚠️ Слишком длинно! Максимум 200 символов.",
        "round_done":        "✅ *Круг {r} завершён!*\n\nВсе ответили.",
        "all_rounds_done":   "🏁 *Все 3 круга завершены!*\n\nПереходим к голосованию...",
        # Голосование
        "vote_title":        "🗳 *Голосование!*\n\nКто шпион? Нажмите на имя:",
        "you_voted":         "✅ Вы проголосовали за *{nick}*",
        "already_voted":     "ℹ️ Вы уже проголосовали.",
        "vote_progress":     "🗳 Проголосовали: {done}/{total}",
        "vote_result":       "📊 *Итоги голосования:*\n\n{results}\n━━━━━━━━━━━━━━\n🕵️ Шпион(ы): *{spies}*\n🗺 Тема: *{theme}*\n━━━━━━━━━━━━━━\n{verdict}",
        "spy_caught":        "🎉 Шпион пойман! Мирные победили!",
        "spy_escaped":       "🕵️ Шпион не пойман! Шпионы победили!",
        "cant_vote_self":    "⚠️ Нельзя голосовать за себя!",
        "use_start":         "Используйте /start для вызова меню.",
        "next_round_in":     "⏳ Следующий круг начнётся через 3 секунды...",
        "vote_in":           "⏳ Голосование начнётся через 3 секунды...",
    },
    "en": {
        "welcome":           "🕵️ *Welcome to «Guess Who's the Spy»!*\n\nChoose mode:",
        "main_menu_title":   "🕵️ *Main Menu*\n\nChoose mode:",
        "btn_online":        "🌐 Play Online",
        "btn_solo":          "📱 One Phone",
        "btn_support":       "💬 Support",
        "btn_settings":      "⚙️ Settings",
        "btn_back":          "🔙 Back",
        "btn_main_menu":     "🏠 Main Menu",
        "support_text":      "💬 *Support*\n\nContact: @YourSupportUsername\nEmail: support@example.com",
        "settings_title":    "⚙️ *Settings*",
        "btn_spy_count":     "🕵️ Spies: {n}  (change)",
        "btn_theme_mode":    "🗺 Theme: {m}  (change)",
        "btn_lang":          "🌍 Language: English  (switch)",
        "btn_nick_set":      "👤 Nick: {nick}  (change)",
        "btn_nick_none":     "👤 Set nickname",
        "theme_auto_label":  "Auto 🎲",
        "theme_manual_label":"Manual ✏️",
        "spy_count_title":   "🕵️ *Choose number of spies:*",
        "btn_spy_1":         "1️⃣ 1 spy",
        "btn_spy_2":         "2️⃣ 2 spies",
        "btn_spy_3":         "3️⃣ 3 spies",
        "spy_saved":         "✅ Spies: {n}",
        "enter_theme":       "✏️ Enter game theme:",
        "theme_saved":       "✅ Theme saved: *{t}*",
        "theme_too_short":   "⚠️ Theme too short. Try again:",
        "enter_nick_prompt": "👤 Enter your nickname (3–15 chars):",
        "nick_bad":          "⚠️ Nickname must be 3–15 characters. Try again:",
        "nick_saved":        "✅ Nickname saved: *{nick}*",
        "nick_required":     "⚠️ Please set a nickname in *Settings* first (/start → Settings).",
        "solo_title":        "📱 *One Phone Game*\n\nHow many players?",
        "solo_theme_q":      "👥 Players: *{n}*\n\nHow to set the theme?",
        "btn_theme_auto":    "🎲 Auto theme",
        "btn_theme_manual":  "✏️ Enter theme",
        "enter_manual_theme":"✏️ Host, enter the theme (spy won't see it):",
        "solo_started":      "🎮 *Game started!*\n\n👥 Players: {p}\n🕵️ Spies: {s}\n\n📱 Pass the phone to *Player 1* and press the button.",
        "btn_show_role":     "👁 Show role (Player {n})",
        "spy_role":          "🕵️ *You are a SPY!*\n\nDon't get caught!",
        "citizen_role":      "😊 *You are a citizen*\n\n🗺 Theme: *{t}*",
        "role_note":         "\n\n_(Remember and pass the phone)_",
        "btn_pass":          "➡️ Pass to Player {n}",
        "btn_start_discuss": "🎮 Start discussion!",
        "pass_phone":        "📱 Pass the phone to *Player {n}*\n\nPlayer {n}, press the button below.",
        "discuss_title":     "🎮 *Discussion!*\n\nAsk questions and find the spy.\nSpies: *{s}*",
        "btn_reveal":        "🔍 Reveal spies",
        "btn_new_game":      "🔄 New game",
        "btn_end_game":      "🏁 End game",
        "end_game_q":        "❓ *End the game?*\n\nSpies will be revealed.",
        "btn_yes_end":       "✅ Yes, end",
        "btn_no_back":       "❌ No, continue",
        "reveal_text":       "🔍 *Result!*\n\n🗺 Theme was: *{t}*\n\n🕵️ Spy(ies): *{spies}*",
        "online_title":      "🌐 *Online Mode*\n\nChoose action:",
        "btn_create_private":"🔒 Create Private Room",
        "btn_join_private":  "🔑 Join by Code",
        "btn_create_public": "🌍 Create Public Room",
        "btn_free_game":     "⚡ Quick Game",
        "enter_code":        "🔑 Enter room code (6 characters):",
        "room_created_private":"🏠 *Private room created!*\n\n🔑 Code: `{code}`\n\nShare with friends.\n\n👥 Players: 1/8\n\n{lst}",
        "room_created_public": "🌍 *Public room created!*\n\nAnyone can join without a code.\n\n👥 Players: 1/8\n\n{lst}",
        "btn_start_game":    "▶️ Start game",
        "btn_close_room":    "❌ Close room",
        "btn_leave_room":    "🚪 Leave room",
        "joined_room":       "✅ You joined the room!\n\n👥 Players: {n}/8\nWaiting for start...\n\n{lst}",
        "player_joined":     "🆕 *{nick}* joined!\n\n👥 Players: {n}/8\n\n{lst}",
        "player_left":       "🚪 *{nick}* left.\n\n👥 Players: {n}/8\n\n{lst}",
        "you_left":          "👋 You left the room.",
        "room_closed":       "❌ Room closed by owner.",
        "room_not_found":    "❌ Room not found. Check the code.",
        "room_started":      "⏳ Game already started. Wait for next round.",
        "room_full":         "⚠️ Room is full (max 8 players).",
        "already_in_room":   "ℹ️ You are already in this room.",
        "no_open_rooms":     "😔 No open rooms available.\nCreate your own or wait.",
        "free_joined":       "⚡ You joined a room!\n\n👥 Players: {n}/8\nWaiting for start...\n\n{lst}",
        "need_more":         "⚠️ Need at least 3 players! Now: {n}",
        "only_owner":        "⚠️ Only the owner can do this.",
        "already_in_other":  "⚠️ You are already in another room. Leave it first.",
        "game_starting":     "🎮 *Game is starting!*",
        "online_spy_role":   "🕵️ *You are a SPY!*\n\nYou don't know the theme. Listen carefully!",
        "online_citizen_role":"😊 *You are a citizen*\n\n🗺 Theme: *{t}*\n\nFind the spy!",
        "btn_role_ok":       "✅ Role received",
        "round_start":       "🔄 *Round {r} of 3*\n\n📋 Order:\n{order}\n\n✍️ Answering: *{nick}*",
        "your_turn":         "💬 *Your turn!* (Round {r}/3)\n\nDescribe the place/theme in *one sentence*.\nOther players will see your answer.",
        "wait_turn":         "⏳ Now answering: *{nick}*\nPlease wait...",
        "answer_sent":       "✅ Answer sent! Wait for your next turn.",
        "player_answered":   "💬 *{nick}*:\n_{text}_",
        "one_sentence_only": "⚠️ One sentence only! No line breaks.\nTry again:",
        "too_long":          "⚠️ Too long! Max 200 characters.",
        "round_done":        "✅ *Round {r} complete!*\n\nEveryone answered.",
        "all_rounds_done":   "🏁 *All 3 rounds complete!*\n\nTime to vote...",
        "vote_title":        "🗳 *Voting!*\n\nWho is the spy? Tap a name:",
        "you_voted":         "✅ You voted for *{nick}*",
        "already_voted":     "ℹ️ You already voted.",
        "vote_progress":     "🗳 Voted: {done}/{total}",
        "vote_result":       "📊 *Voting results:*\n\n{results}\n━━━━━━━━━━━━━━\n🕵️ Spy(ies): *{spies}*\n🗺 Theme: *{theme}*\n━━━━━━━━━━━━━━\n{verdict}",
        "spy_caught":        "🎉 Spy caught! Citizens win!",
        "spy_escaped":       "🕵️ Spy escaped! Spies win!",
        "cant_vote_self":    "⚠️ You can't vote for yourself!",
        "use_start":         "Use /start to open the menu.",
        "next_round_in":     "⏳ Next round starts in 3 seconds...",
        "vote_in":           "⏳ Voting starts in 3 seconds...",
    }
}

def tx(uid, key, **kwargs):
    lang = get_settings(uid).get("lang", "ru")
    text = T[lang].get(key, T["ru"].get(key, f"[{key}]"))
    if kwargs:
        try:
            text = text.format(**kwargs)
        except Exception:
            pass
    return text

# ─────────────────────────────────────────────
#  ХРАНИЛИЩЕ
# ─────────────────────────────────────────────
user_settings = {}
solo_games    = {}
online_rooms  = {}
user_states   = {}
user_room     = {}   # uid -> room_code

# ─────────────────────────────────────────────
#  НАСТРОЙКИ
# ─────────────────────────────────────────────
def get_settings(uid):
    if uid not in user_settings:
        user_settings[uid] = {
            "spy_count":    1,
            "theme_mode":   "auto",
            "manual_theme": "",
            "lang":         "ru",
            "nick":         "",
        }
    return user_settings[uid]

def get_nick(uid):
    return get_settings(uid).get("nick", "")

# ─────────────────────────────────────────────
#  FSM
# ─────────────────────────────────────────────
def set_state(uid, state, data=None):
    user_states[uid] = {"state": state, "data": data or {}}

def get_state(uid):
    return user_states.get(uid, {"state": None, "data": {}})

def clear_state(uid):
    user_states.pop(uid, None)

# ─────────────────────────────────────────────
#  УТИЛИТЫ
# ─────────────────────────────────────────────
def gen_code():
    while True:
        c = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
        if c not in online_rooms:
            return c

def players_list_str(room):
    lines = []
    for i, (pid, pd) in enumerate(room["players"].items(), 1):
        crown = " 👑" if pid == room["owner"] else ""
        lines.append(f"  {i}. {pd['nick']}{crown}")
    return "\n".join(lines)

def safe_send(chat_id, text, **kwargs):
    try:
        return bot.send_message(chat_id, text, parse_mode="Markdown", **kwargs)
    except Exception as e:
        print(f"[send error] {chat_id}: {e}")
    return None

def safe_edit_text(chat_id, msg_id, text, **kwargs):
    try:
        bot.edit_message_text(text, chat_id, msg_id, parse_mode="Markdown", **kwargs)
    except Exception as e:
        print(f"[edit error]: {e}")

def answer_cb(call, text=""):
    try:
        bot.answer_callback_query(call.id, text)
    except Exception:
        pass

def edit_call(call, text, kb=None):
    try:
        bot.edit_message_text(
            text, call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=kb
        )
    except Exception as e:
        print(f"[edit_call]: {e}")

def notify_all_room(code, text_key, extra_kb=False, **kwargs):
    """Отправить сообщение всем в комнате."""
    room = online_rooms.get(code)
    if not room:
        return
    for pid, pd in room["players"].items():
        try:
            kb = kb_member(pid, code) if extra_kb and pid != room["owner"] else (kb_owner(pid, code) if extra_kb else None)
            bot.send_message(pd["chat_id"], tx(pid, text_key, **kwargs), parse_mode="Markdown", reply_markup=kb)
        except Exception:
            pass

# ─────────────────────────────────────────────
#  КЛАВИАТУРЫ
# ─────────────────────────────────────────────
def kb_main(uid):
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_online"),   callback_data="online_menu"),
        types.InlineKeyboardButton(tx(uid,"btn_solo"),     callback_data="solo_menu"),
        types.InlineKeyboardButton(tx(uid,"btn_support"),  callback_data="support"),
        types.InlineKeyboardButton(tx(uid,"btn_settings"), callback_data="settings_menu"),
    )
    return m

def kb_back_main(uid):
    m = types.InlineKeyboardMarkup()
    m.add(types.InlineKeyboardButton(tx(uid,"btn_main_menu"), callback_data="main_menu"))
    return m

def kb_settings(uid):
    s    = get_settings(uid)
    nick = s.get("nick","")
    mode_label = tx(uid,"theme_auto_label") if s["theme_mode"]=="auto" else tx(uid,"theme_manual_label")
    nick_label = tx(uid,"btn_nick_set",nick=nick) if nick else tx(uid,"btn_nick_none")
    m = types.InlineKeyboardMarkup(row_width=1)
    m.add(
        types.InlineKeyboardButton(nick_label,                              callback_data="settings_nick"),
        types.InlineKeyboardButton(tx(uid,"btn_spy_count",n=s["spy_count"]),callback_data="settings_spy_menu"),
        types.InlineKeyboardButton(tx(uid,"btn_theme_mode",m=mode_label),   callback_data="settings_theme_toggle"),
        types.InlineKeyboardButton(tx(uid,"btn_lang"),                       callback_data="settings_lang_toggle"),
        types.InlineKeyboardButton(tx(uid,"btn_main_menu"),                  callback_data="main_menu"),
    )
    return m

def kb_spy_count(uid):
    m = types.InlineKeyboardMarkup(row_width=3)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_spy_1"), callback_data="set_spy_1"),
        types.InlineKeyboardButton(tx(uid,"btn_spy_2"), callback_data="set_spy_2"),
        types.InlineKeyboardButton(tx(uid,"btn_spy_3"), callback_data="set_spy_3"),
    )
    m.add(types.InlineKeyboardButton(tx(uid,"btn_back"), callback_data="settings_menu"))
    return m

def kb_solo_players(uid):
    m = types.InlineKeyboardMarkup(row_width=3)
    m.add(*[types.InlineKeyboardButton(str(n), callback_data=f"solo_players_{n}") for n in range(3,9)])
    m.add(types.InlineKeyboardButton(tx(uid,"btn_main_menu"), callback_data="main_menu"))
    return m

def kb_solo_theme(uid):
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_theme_auto"),   callback_data="solo_theme_auto"),
        types.InlineKeyboardButton(tx(uid,"btn_theme_manual"), callback_data="solo_theme_manual"),
    )
    m.add(types.InlineKeyboardButton(tx(uid,"btn_back"), callback_data="solo_menu"))
    return m

def kb_show_role(uid, idx):
    m = types.InlineKeyboardMarkup()
    m.add(types.InlineKeyboardButton(tx(uid,"btn_show_role",n=idx+1), callback_data=f"show_role_{idx}"))
    return m

def kb_after_role(uid, idx, total):
    m = types.InlineKeyboardMarkup()
    if idx + 1 < total:
        m.add(types.InlineKeyboardButton(tx(uid,"btn_pass",n=idx+2), callback_data=f"next_player_{idx+1}"))
    else:
        m.add(types.InlineKeyboardButton(tx(uid,"btn_start_discuss"), callback_data="solo_start_discuss"))
    return m

def kb_discussion(uid):
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_reveal"),   callback_data="solo_reveal"),
        types.InlineKeyboardButton(tx(uid,"btn_end_game"), callback_data="solo_end_confirm"),
    )
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_new_game"),  callback_data="solo_menu"),
        types.InlineKeyboardButton(tx(uid,"btn_main_menu"), callback_data="main_menu"),
    )
    return m

def kb_end_confirm(uid):
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_yes_end"), callback_data="solo_reveal"),
        types.InlineKeyboardButton(tx(uid,"btn_no_back"), callback_data="solo_start_discuss"),
    )
    return m

def kb_online_menu(uid):
    m = types.InlineKeyboardMarkup(row_width=1)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_create_private"), callback_data="online_create_private"),
        types.InlineKeyboardButton(tx(uid,"btn_join_private"),   callback_data="online_join_private"),
        types.InlineKeyboardButton(tx(uid,"btn_create_public"),  callback_data="online_create_public"),
        types.InlineKeyboardButton(tx(uid,"btn_free_game"),      callback_data="online_free_game"),
        types.InlineKeyboardButton(tx(uid,"btn_main_menu"),      callback_data="main_menu"),
    )
    return m

def kb_owner(uid, code):
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton(tx(uid,"btn_start_game"), callback_data=f"online_start_{code}"),
        types.InlineKeyboardButton(tx(uid,"btn_close_room"), callback_data=f"online_close_{code}"),
    )
    return m

def kb_member(uid, code):
    m = types.InlineKeyboardMarkup()
    m.add(types.InlineKeyboardButton(tx(uid,"btn_leave_room"), callback_data=f"online_leave_{code}"))
    return m

def kb_role_ok(uid):
    m = types.InlineKeyboardMarkup()
    m.add(types.InlineKeyboardButton(tx(uid,"btn_role_ok"), callback_data="online_role_ok"))
    return m

def kb_vote(uid, room_code):
    """Голосование — все игроки кроме себя."""
    room = online_rooms.get(room_code)
    if not room:
        return types.InlineKeyboardMarkup()
    m = types.InlineKeyboardMarkup(row_width=1)
    for pid, pd in room["players"].items():
        if pid != uid:
            m.add(types.InlineKeyboardButton(
                f"🎯 {pd['nick']}",
                callback_data=f"vote_{room_code}_{pid}"
            ))
    return m

# ─────────────────────────────────────────────
#  /start
# ─────────────────────────────────────────────
@bot.message_handler(commands=["start"])
def cmd_start(msg):
    uid = msg.from_user.id
    clear_state(uid)
    bot.send_message(msg.chat.id, tx(uid,"welcome"), parse_mode="Markdown", reply_markup=kb_main(uid))

# ─────────────────────────────────────────────
#  ВХОДЯЩИЕ СООБЩЕНИЯ (FSM)
# ─────────────────────────────────────────────
@bot.message_handler(func=lambda m: True)
def handle_text(msg):
    uid   = msg.from_user.id
    cid   = msg.chat.id
    text  = msg.text.strip() if msg.text else ""
    info  = get_state(uid)
    state = info["state"]

    # ── Одиночная: тема ───────────────────────
    if state == "solo_wait_theme":
        if len(text) < 2:
            safe_send(cid, tx(uid,"theme_too_short"))
            return
        data = info["data"]
        data["theme"] = text
        clear_state(uid)
        launch_solo(cid, uid, data)

    # ── Настройки: тема ───────────────────────
    elif state == "settings_wait_theme":
        if len(text) < 2:
            safe_send(cid, tx(uid,"theme_too_short"))
            return
        s = get_settings(uid)
        s["theme_mode"]   = "manual"
        s["manual_theme"] = text
        clear_state(uid)
        safe_send(cid, tx(uid,"theme_saved",t=text), reply_markup=kb_settings(uid))

    # ── Настройки: ник ────────────────────────
    elif state == "settings_wait_nick":
        if not (3 <= len(text) <= 15):
            safe_send(cid, tx(uid,"nick_bad"))
            return
        get_settings(uid)["nick"] = text
        clear_state(uid)
        safe_send(cid, tx(uid,"nick_saved",nick=text), reply_markup=kb_settings(uid))

    # ── Онлайн: код комнаты ───────────────────
    elif state == "online_wait_code":
        code = text.upper()
        clear_state(uid)
        _join_room(cid, uid, code)

    # ── Онлайн: ответ в круге ─────────────────
    elif state == "online_answering":
        _handle_online_answer(uid, cid, text, info)

    else:
        safe_send(cid, tx(uid,"use_start"))

# ─────────────────────────────────────────────
#  ОНЛАЙН ОТВЕТ — вынесено отдельно
# ─────────────────────────────────────────────
def _handle_online_answer(uid, cid, text, info):
    room_code = info["data"].get("room_code")
    room = online_rooms.get(room_code)
    if not room or room.get("status") != "rounds":
        clear_state(uid)
        return

    order   = room.get("answer_order", [])
    cur_idx = room.get("cur_answer_idx", 0)

    if not order or cur_idx >= len(order):
        return

    if order[cur_idx] != uid:
        cur_nick = room["players"].get(order[cur_idx],{}).get("nick","?")
        safe_send(cid, tx(uid,"wait_turn",nick=cur_nick))
        return

    # Проверки
    if "\n" in text:
        safe_send(cid, tx(uid,"one_sentence_only"))
        return
    if len(text) > 200:
        safe_send(cid, tx(uid,"too_long"))
        return
    if len(text) < 2:
        safe_send(cid, tx(uid,"one_sentence_only"))
        return

    cur_round = room.get("cur_round", 1)
    room.setdefault("round_answers", {}).setdefault(cur_round, {})[uid] = text
    clear_state(uid)

    safe_send(cid, tx(uid,"answer_sent"))

    # Рассылаем ответ всем остальным
    nick = room["players"][uid]["nick"]
    for pid, pd in room["players"].items():
        if pid != uid:
            try:
                bot.send_message(pd["chat_id"], tx(pid,"player_answered",nick=nick,text=text), parse_mode="Markdown")
            except Exception:
                pass

    _next_answer(room_code)

# ─────────────────────────────────────────────
#  CALLBACK
# ─────────────────────────────────────────────
@bot.callback_query_handler(func=lambda c: True)
def handle_cb(call):
    uid  = call.from_user.id
    cid  = call.message.chat.id
    data = call.data

    # ── Главное меню ──────────────────────────
    if data == "main_menu":
        clear_state(uid)
        answer_cb(call)
        edit_call(call, tx(uid,"main_menu_title"), kb_main(uid))

    elif data == "support":
        answer_cb(call)
        edit_call(call, tx(uid,"support_text"), kb_back_main(uid))

    # ══ НАСТРОЙКИ ═════════════════════════════
    elif data == "settings_menu":
        answer_cb(call)
        edit_call(call, tx(uid,"settings_title"), kb_settings(uid))

    elif data == "settings_nick":
        answer_cb(call)
        set_state(uid, "settings_wait_nick")
        safe_send(cid, tx(uid,"enter_nick_prompt"))

    elif data == "settings_spy_menu":
        answer_cb(call)
        edit_call(call, tx(uid,"spy_count_title"), kb_spy_count(uid))

    elif data.startswith("set_spy_"):
        n = int(data[-1])
        get_settings(uid)["spy_count"] = n
        answer_cb(call, tx(uid,"spy_saved",n=n))
        edit_call(call, tx(uid,"settings_title"), kb_settings(uid))

    elif data == "settings_theme_toggle":
        s = get_settings(uid)
        if s["theme_mode"] == "auto":
            set_state(uid, "settings_wait_theme")
            answer_cb(call)
            safe_send(cid, tx(uid,"enter_theme"))
        else:
            s["theme_mode"]   = "auto"
            s["manual_theme"] = ""
            answer_cb(call, "✅")
            edit_call(call, tx(uid,"settings_title"), kb_settings(uid))

    elif data == "settings_lang_toggle":
        s = get_settings(uid)
        s["lang"] = "en" if s.get("lang","ru") == "ru" else "ru"
        answer_cb(call, "✅")
        edit_call(call, tx(uid,"settings_title"), kb_settings(uid))

    # ══ ОДИНОЧНАЯ ИГРА ════════════════════════
    elif data == "solo_menu":
        clear_state(uid)
        answer_cb(call)
        edit_call(call, tx(uid,"solo_title"), kb_solo_players(uid))

    elif data.startswith("solo_players_"):
        n = int(data.split("_")[-1])
        set_state(uid, "solo_choose_theme", {"player_count": n})
        answer_cb(call)
        edit_call(call, tx(uid,"solo_theme_q",n=n), kb_solo_theme(uid))

    elif data == "solo_theme_auto":
        info = get_state(uid)
        pc   = info["data"].get("player_count", 4)
        clear_state(uid)
        answer_cb(call)
        launch_solo(cid, uid, {
            "player_count": pc,
            "theme":        get_random_theme(uid),
            "spy_count":    get_settings(uid)["spy_count"]
        })

    elif data == "solo_theme_manual":
        info = get_state(uid)
        pc   = info["data"].get("player_count", 4)
        set_state(uid, "solo_wait_theme", {"player_count": pc})
        answer_cb(call)
        safe_send(cid, tx(uid,"enter_manual_theme"))

    elif data.startswith("show_role_"):
        idx  = int(data.split("_")[-1])
        game = solo_games.get(uid)
        if not game:
            answer_cb(call, "❌")
            return
        answer_cb(call)
        role = game["roles"][idx]
        role_text = tx(uid,"spy_role") if role=="spy" else tx(uid,"citizen_role",t=game["theme"])
        edit_call(
            call,
            f"👤 *Игрок {idx+1}*\n\n{role_text}{tx(uid,'role_note')}",
            kb_after_role(uid, idx, game["player_count"])
        )

    elif data.startswith("next_player_"):
        idx  = int(data.split("_")[-1])
        game = solo_games.get(uid)
        if not game:
            answer_cb(call, "❌")
            return
        answer_cb(call)
        edit_call(call, tx(uid,"pass_phone",n=idx+1), kb_show_role(uid,idx))

    elif data == "solo_start_discuss":
        game = solo_games.get(uid)
        if not game:
            answer_cb(call)
            return
        answer_cb(call)
        sc = sum(1 for r in game["roles"] if r=="spy")
        edit_call(call, tx(uid,"discuss_title",s=sc), kb_discussion(uid))

    elif data == "solo_end_confirm":
        answer_cb(call)
        edit_call(call, tx(uid,"end_game_q"), kb_end_confirm(uid))

    elif data == "solo_reveal":
        game = solo_games.get(uid)
        answer_cb(call)
        if not game:
            edit_call(call, tx(uid,"main_menu_title"), kb_main(uid))
            return
        spies = [f"Игрок {i+1}" for i,r in enumerate(game["roles"]) if r=="spy"]
        spy_str = ", ".join(spies)
        kb = types.InlineKeyboardMarkup(row_width=2)
        kb.add(
            types.InlineKeyboardButton(tx(uid,"btn_new_game"),  callback_data="solo_menu"),
            types.InlineKeyboardButton(tx(uid,"btn_main_menu"), callback_data="main_menu"),
        )
        edit_call(call, tx(uid,"reveal_text",t=game["theme"],spies=spy_str), kb)
        solo_games.pop(uid, None)

    # ══ ОНЛАЙН ════════════════════════════════
    elif data == "online_menu":
        answer_cb(call)
        edit_call(call, tx(uid,"online_title"), kb_online_menu(uid))

    elif data == "online_create_private":
        nick = get_nick(uid)
        if not nick:
            answer_cb(call)
            safe_send(cid, tx(uid,"nick_required"))
            return
        answer_cb(call)
        _create_room(cid, uid, nick, public=False)

    elif data == "online_create_public":
        nick = get_nick(uid)
        if not nick:
            answer_cb(call)
            safe_send(cid, tx(uid,"nick_required"))
            return
        answer_cb(call)
        _create_room(cid, uid, nick, public=True)

    elif data == "online_join_private":
        nick = get_nick(uid)
        if not nick:
            answer_cb(call)
            safe_send(cid, tx(uid,"nick_required"))
            return
        answer_cb(call)
        set_state(uid, "online_wait_code")
        safe_send(cid, tx(uid,"enter_code"))

    elif data == "online_free_game":
        nick = get_nick(uid)
        if not nick:
            answer_cb(call)
            safe_send(cid, tx(uid,"nick_required"))
            return
        answer_cb(call)
        _free_join(cid, uid, nick)

    elif data.startswith("online_start_"):
        code = data[len("online_start_"):]
        _start_online_game(call, uid, code)

    elif data.startswith("online_close_"):
        code = data[len("online_close_"):]
        _close_room(call, uid, code)

    elif data.startswith("online_leave_"):
        code = data[len("online_leave_"):]
        _leave_room(call, uid, code)

    elif data == "online_role_ok":
        answer_cb(call, "✅")
        try:
            bot.edit_message_reply_markup(cid, call.message.message_id, reply_markup=None)
        except Exception:
            pass

    elif data.startswith("vote_"):
        # vote_{room_code}_{target_uid}
        parts     = data.split("_", 2)
        room_code = parts[1]
        target_uid= int(parts[2])
        _process_vote(call, uid, room_code, target_uid)

    else:
        answer_cb(call, "❓")

# ─────────────────────────────────────────────
#  ОДИНОЧНАЯ ИГРА
# ─────────────────────────────────────────────
def launch_solo(cid, uid, gd):
    pc    = gd["player_count"]
    sc    = min(gd["spy_count"], pc - 1)
    roles = ["spy"]*sc + ["citizen"]*(pc-sc)
    random.shuffle(roles)
    solo_games[uid] = {
        "player_count": pc,
        "theme":        gd["theme"],
        "spy_count":    sc,
        "roles":        roles,
    }
    safe_send(cid, tx(uid,"solo_started",p=pc,s=sc), reply_markup=kb_show_role(uid,0))

# ─────────────────────────────────────────────
#  ОНЛАЙН — КОМНАТЫ
# ─────────────────────────────────────────────
def _check_already_in_room(cid, uid):
    """True если игрок уже в комнате (и она ещё существует)."""
    if uid in user_room:
        code = user_room[uid]
        if code in online_rooms and uid in online_rooms[code]["players"]:
            safe_send(cid, tx(uid,"already_in_other"))
            return True
        else:
            user_room.pop(uid, None)
    return False

def _create_room(cid, uid, nick, public=False):
    if _check_already_in_room(cid, uid):
        return
    code = gen_code()
    online_rooms[code] = {
        "owner":          uid,
        "public":         public,
        "players":        {uid: {"nick": nick, "chat_id": cid}},
        "status":         "waiting",
        "cur_round":      0,
        "answer_order":   [],
        "cur_answer_idx": 0,
        "round_answers":  {},
        "votes":          {},
        "roles":          {},
        "theme":          "",
    }
    user_room[uid] = code
    lst = players_list_str(online_rooms[code])
    if public:
        safe_send(cid, tx(uid,"room_created_public",lst=lst), reply_markup=kb_owner(uid,code))
    else:
        safe_send(cid, tx(uid,"room_created_private",code=code,lst=lst), reply_markup=kb_owner(uid,code))

def _join_room(cid, uid, code):
    if _check_already_in_room(cid, uid):
        return
    nick = get_nick(uid)
    room = online_rooms.get(code)
    if not room:
        safe_send(cid, tx(uid,"room_not_found"), reply_markup=kb_online_menu(uid))
        return
    if room["status"] != "waiting":
        safe_send(cid, tx(uid,"room_started"), reply_markup=kb_online_menu(uid))
        return
    if len(room["players"]) >= 8:
        safe_send(cid, tx(uid,"room_full"), reply_markup=kb_online_menu(uid))
        return
    if uid in room["players"]:
        safe_send(cid, tx(uid,"already_in_room"))
        return

    room["players"][uid] = {"nick": nick, "chat_id": cid}
    user_room[uid] = code
    n   = len(room["players"])
    lst = players_list_str(room)
    owner = room["owner"]

    safe_send(cid, tx(uid,"joined_room",n=n,lst=lst), reply_markup=kb_member(uid,code))

    for pid, pd in room["players"].items():
        if pid == uid:
            continue
        is_owner = pid == owner
        try:
            bot.send_message(
                pd["chat_id"],
                tx(pid,"player_joined",nick=nick,n=n,lst=lst),
                parse_mode="Markdown",
                reply_markup=kb_owner(pid,code) if is_owner else kb_member(pid,code)
            )
        except Exception:
            pass

def _free_join(cid, uid, nick):
    if _check_already_in_room(cid, uid):
        return
    candidates = [
        (code, room) for code, room in online_rooms.items()
        if room["public"]
        and room["status"] == "waiting"
        and len(room["players"]) < 8
        and uid not in room["players"]
    ]
    if not candidates:
        safe_send(cid, tx(uid,"no_open_rooms"), reply_markup=kb_online_menu(uid))
        return

    code, room = random.choice(candidates)
    room["players"][uid] = {"nick": nick, "chat_id": cid}
    user_room[uid] = code
    n   = len(room["players"])
    lst = players_list_str(room)
    owner = room["owner"]

    safe_send(cid, tx(uid,"free_joined",n=n,lst=lst), reply_markup=kb_member(uid,code))

    for pid, pd in room["players"].items():
        if pid == uid:
            continue
        is_owner = pid == owner
        try:
            bot.send_message(
                pd["chat_id"],
                tx(pid,"player_joined",nick=nick,n=n,lst=lst),
                parse_mode="Markdown",
                reply_markup=kb_owner(pid,code) if is_owner else kb_member(pid,code)
            )
        except Exception:
            pass

def _leave_room(call, uid, code):
    room = online_rooms.get(code)
    if not room or uid not in room["players"]:
        answer_cb(call, "❌")
        return

    nick = room["players"][uid]["nick"]
    del room["players"][uid]
    user_room.pop(uid, None)
    clear_state(uid)
    answer_cb(call)

    try:
        bot.edit_message_text(
            tx(uid,"you_left"), call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=kb_online_menu(uid)
        )
    except Exception:
        pass

    if not room["players"]:
        online_rooms.pop(code, None)
        return

    # Если ушёл владелец — передаём права следующему
    if room["owner"] == uid:
        new_owner = next(iter(room["players"]))
        room["owner"] = new_owner
        try:
            bot.send_message(
                room["players"][new_owner]["chat_id"],
                "👑 Вы стали новым владельцем комнаты!",
                parse_mode="Markdown",
                reply_markup=kb_owner(new_owner, code)
            )
        except Exception:
            pass

    n   = len(room["players"])
    lst = players_list_str(room)
    for pid, pd in room["players"].items():
        is_owner = pid == room["owner"]
        try:
            bot.send_message(
                pd["chat_id"],
                tx(pid,"player_left",nick=nick,n=n,lst=lst),
                parse_mode="Markdown",
                reply_markup=kb_owner(pid,code) if is_owner else kb_member(pid,code)
            )
        except Exception:
            pass

def _close_room(call, uid, code):
    room = online_rooms.get(code)
    if not room:
        answer_cb(call, "❌")
        return
    if room["owner"] != uid:
        answer_cb(call, tx(uid,"only_owner"))
        return
    answer_cb(call)
    for pid, pd in room["players"].items():
        user_room.pop(pid, None)
        clear_state(pid)
        try:
            bot.send_message(pd["chat_id"], tx(pid,"room_closed"), parse_mode="Markdown",
                             reply_markup=kb_online_menu(pid))
        except Exception:
            pass
    online_rooms.pop(code, None)

# ─────────────────────────────────────────────
#  СТАРТ ОНЛАЙН ИГРЫ
# ─────────────────────────────────────────────
def _start_online_game(call, uid, code):
    room = online_rooms.get(code)
    if not room:
        answer_cb(call, "❌")
        return
    if room["owner"] != uid:
        answer_cb(call, tx(uid,"only_owner"))
        return
    n = len(room["players"])
    if n < 3:
        answer_cb(call, tx(uid,"need_more",n=n))
        return

    answer_cb(call)
    room["status"]        = "playing"
    room["round_answers"] = {}
    room["votes"]         = {}

    # Тема
    s = get_settings(uid)
    theme = s["manual_theme"] if s["theme_mode"] == "manual" and s["manual_theme"] else get_random_theme(uid)
    room["theme"] = theme

    # Роли
    sc   = min(s["spy_count"], n - 1)
    pids = list(room["players"].keys())
    roles_list = ["spy"]*sc + ["citizen"]*(n-sc)
    random.shuffle(roles_list)
    room["roles"] = {pids[i]: roles_list[i] for i in range(n)}

    # Рассылаем роли
    for pid, pd in room["players"].items():
        role = room["roles"][pid]
        txt  = tx(pid,"online_spy_role") if role=="spy" else tx(pid,"online_citizen_role",t=theme)
        try:
            bot.send_message(
                pd["chat_id"],
                f"{tx(pid,'game_starting')}\n\n{txt}",
                parse_mode="Markdown",
                reply_markup=kb_role_ok(pid)
            )
        except Exception:
            pass

    # Запускаем круги через 4 сек
    def delayed():
        time.sleep(4)
        _start_round(code, 1)
    threading.Thread(target=delayed, daemon=True).start()

# ─────────────────────────────────────────────
#  3 КРУГА ОПРОСА
# ─────────────────────────────────────────────
def _start_round(code, rnd):
    room = online_rooms.get(code)
    if not room:
        return

    if rnd > 3:
        # Уведомляем что все круги завершены
        for pid, pd in room["players"].items():
            try:
                bot.send_message(pd["chat_id"], tx(pid,"all_rounds_done"), parse_mode="Markdown")
            except Exception:
                pass
        # Голосование через 3 сек
        def go_vote():
            time.sleep(3)
            _start_voting(code)
        threading.Thread(target=go_vote, daemon=True).start()
        return

    room["status"]    = "rounds"
    room["cur_round"] = rnd
    room["round_answers"].setdefault(rnd, {})

    # Случайный порядок
    pids = list(room["players"].keys())
    random.shuffle(pids)
    room["answer_order"]   = pids
    room["cur_answer_idx"] = 0

    order_str  = "\n".join([f"  {i+1}. {room['players'][p]['nick']}" for i,p in enumerate(pids)])
    first_nick = room["players"][pids[0]]["nick"]

    # Уведомляем всех о начале круга
    for pid, pd in room["players"].items():
        try:
            bot.send_message(
                pd["chat_id"],
                tx(pid,"round_start",r=rnd,order=order_str,nick=first_nick),
                parse_mode="Markdown"
            )
        except Exception:
            pass

    # Просим первого
    _ask_player(code, 0)

def _ask_player(code, idx):
    room = online_rooms.get(code)
    if not room:
        return

    order = room.get("answer_order", [])
    if idx >= len(order):
        # Все ответили в этом круге
        rnd = room["cur_round"]
        for pid, pd in room["players"].items():
            try:
                bot.send_message(pd["chat_id"], tx(pid,"round_done",r=rnd), parse_mode="Markdown")
            except Exception:
                pass
        # Следующий круг через 3 сек
        def next_round():
            time.sleep(3)
            _start_round(code, rnd + 1)
        threading.Thread(target=next_round, daemon=True).start()
        return

    pid = order[idx]
    pd  = room["players"].get(pid)
    if not pd:
        _next_answer(code)
        return

    rnd = room["cur_round"]
    room["cur_answer_idx"] = idx

    # Ставим состояние текущему игроку
    set_state(pid, "online_answering", {"room_code": code})

    try:
        bot.send_message(pd["chat_id"], tx(pid,"your_turn",r=rnd), parse_mode="Markdown")
    except Exception:
        pass

    # Остальным — ждать
    for other_pid, opd in room["players"].items():
        if other_pid != pid:
            try:
                bot.send_message(opd["chat_id"], tx(other_pid,"wait_turn",nick=pd["nick"]), parse_mode="Markdown")
            except Exception:
                pass

def _next_answer(code):
    room = online_rooms.get(code)
    if not room:
        return
    idx = room.get("cur_answer_idx", 0) + 1
    room["cur_answer_idx"] = idx
    _ask_player(code, idx)

# ─────────────────────────────────────────────
#  ГОЛОСОВАНИЕ
# ─────────────────────────────────────────────
def _start_voting(code):
    room = online_rooms.get(code)
    if not room:
        return
    room["status"] = "voting"
    room["votes"]  = {}

    for pid, pd in room["players"].items():
        try:
            bot.send_message(
                pd["chat_id"],
                tx(pid,"vote_title"),
                parse_mode="Markdown",
                reply_markup=kb_vote(pid, code)
            )
        except Exception:
            pass

def _process_vote(call, uid, room_code, target_uid):
    room = online_rooms.get(room_code)
    if not room or room.get("status") != "voting":
        answer_cb(call, "❌")
        return
    if uid not in room["players"]:
        answer_cb(call, "❌")
        return
    if uid == target_uid:
        answer_cb(call, tx(uid,"cant_vote_self"))
        return
    if uid in room["votes"]:
        answer_cb(call, tx(uid,"already_voted"))
        return

    room["votes"][uid] = target_uid
    target_nick = room["players"].get(target_uid, {}).get("nick", "?")
    answer_cb(call, tx(uid,"you_voted",nick=target_nick))

    # Убираем кнопки голосования у проголосовавшего
    try:
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    except Exception:
        pass

    total = len(room["players"])
    done  = len(room["votes"])

    # Прогресс для всех
    for pid, pd in room["players"].items():
        try:
            bot.send_message(pd["chat_id"], tx(pid,"vote_progress",done=done,total=total), parse_mode="Markdown")
        except Exception:
            pass

    if done >= total:
        _finish_voting(room_code)

def _finish_voting(code):
    room = online_rooms.get(code)
    if not room:
        return

    votes   = room["votes"]
    players = room["players"]
    roles   = room["roles"]
    theme   = room["theme"]

    # Подсчёт
    tally = {}
    for target in votes.values():
        tally[target] = tally.get(target, 0) + 1

    # Кто получил больше голосов
    if tally:
        max_v      = max(tally.values())
        top        = [p for p,v in tally.items() if v==max_v]
        eliminated = top[0] if len(top)==1 else random.choice(top)
    else:
        eliminated = None

    # Результаты
    result_lines = []
    for pid, pd in players.items():
        cnt   = tally.get(pid, 0)
        is_spy= "🕵️" if roles.get(pid)=="spy" else "😊"
        result_lines.append(f"{is_spy} {pd['nick']}: {cnt} гол.")
    results_str = "\n".join(result_lines)

    # Шпионы
    spy_nicks = [pd["nick"] for pid,pd in players.items() if roles.get(pid)=="spy"]
    spies_str = ", ".join(spy_nicks) if spy_nicks else "—"

    # Победа?
    elim_is_spy  = roles.get(eliminated) == "spy" if eliminated else False
    spy_pids     = [p for p,r in roles.items() if r=="spy"]
    # Считаем пойманными всех шпионов с max голосами
    caught_all   = elim_is_spy and len(spy_pids) == 1

    verdict_key = "spy_caught" if caught_all else "spy_escaped"

    # Отправляем всем
    for pid, pd in players.items():
        try:
            bot.send_message(
                pd["chat_id"],
                tx(pid,"vote_result",
                   results=results_str,
                   spies=spies_str,
                   theme=theme,
                   verdict=tx(pid,verdict_key)),
                parse_mode="Markdown",
                reply_markup=kb_online_menu(pid)
            )
        except Exception:
            pass

    # Чистим
    for pid in list(players.keys()):
        user_room.pop(pid, None)
        clear_state(pid)
    online_rooms.pop(code, None)

# ─────────────────────────────────────────────
#  ЗАПУСК
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("🤖 Бот запущен! Ctrl+C для остановки.")
    bot.infinity_polling(timeout=60, long_polling_timeout=30)