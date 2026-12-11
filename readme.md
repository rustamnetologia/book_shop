# Книжный магазин (SQLAlchemy)

Система для хранения информации об издателях (авторах), их книгах, магазинах и продажах.

## Описание

Проект демонстрирует работу с реляционной базой данных через **SQLAlchemy ORM**.  
Реализованы:
- Модели таблиц: `publisher`, `book`, `shop`, `stock`, `sale`
- Загрузка тестовых данных из **JSON**
- Поиск и вывод продаж книг по имени или ID издателя

---

## Требования

- Python 3.9+
- PostgreSQL
- pip и виртуальное окружение (рекомендуется)

---

## Установка и запуск

### 1. Клонировать репозиторий
```bash
git clone <git@github.com:rustamnetologia/book_shop.git>
cd books_project


2. Создать виртуальное окружение
bash
python3 -m venv venv
source venv/bin/activate      # для macOS/Linux
# venv\Scripts\activate       # для Windows
3. Установить зависимости
bash
pip install -r requirements.txt
4. Настроить переменные окружения
Скопировать шаблон и заполнить своими данными:

bash
cp .env.example .env
Отредактируйте .env:

env
DB_USER=postgres
DB_PASSWORD=ваш_пароль
DB_HOST=localhost
DB_PORT=5432
DB_NAME=books_db
5. Создать базу данных в PostgreSQL
bash
createdb -U postgres books_db
(если запросит пароль — введите пароль пользователя postgres)

6. Запустить программу
bash
python3 main2.py
Пример использования
После запуска программа:

Создаст таблицы (если их нет)

Загрузит тестовые данные из fixtures/data.json

Попросит ввести имя или ID издателя

Пример ввода:

text
Введите имя или ID издателя: Пушкин
Пример вывода:

text
✅ Подключение к БД успешно!
✅ Данные успешно загружены!

📚 Продажи книг издателя 'Пушкин':
----------------------------------------------------------------------
Капитанская дочка | Буквоед | 600.00 | 09-11-2022
Руслан и Людмила  | Буквоед | 500.00 | 08-11-2022
Капитанская дочка | Лабиринт | 580.00 | 05-11-2022
Структура проекта
text
books_project/
├── main2.py              # Главный скрипт
├── models2.py            # Модели SQLAlchemy
├── requirements.txt      # Зависимости
├── .env.example          # Шаблон переменных окружения
├── .gitignore            # Игнорируемые файлы
├── README.md             # Этот файл
└── fixtures/
    └── data.json         # Тестовые данные
Зависимости
Все зависимости указаны в requirements.txt. Основные:

sqlalchemy — ORM

psycopg2-binary — драйвер PostgreSQL

python-dotenv — работа с переменными окружения

Установка одной командой:

bash
pip install -r requirements.txt
Лицензия
