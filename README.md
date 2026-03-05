# Telegram VPN Bot

Telegram-бот для продажи VPN-доступа на базе Xray (x-ui) с протоколом VLESS Reality.

## 🚀 Функционал

### Пользователи:
- 🔑 Управление VPN-ключами (создание, просмотр, продление)
- 💳 Покупка новых ключей с разными тарифами
- 🎁 Система промокодов (процентные, фиксированные, бонусные дни)
- 👥 Реферальная программа с бонусами
- 📱 Получение VLESS-конфигураций и QR-кодов
- ⏰ Уведомления об окончании подписки

### Администраторы:
- ✅ Подтверждение ручных платежей
- 🎁 Создание и управление промокодами
- 📊 Просмотр статистики
- 👥 Управление пользователями
- 🔄 Синхронизация с x-ui
- 📢 Рассылка сообщений

## 📋 Требования

- Python 3.10+
- Xray с панелью x-ui
- Telegram Bot Token

## 🛠️ Установка

### 1. Клонирование репозитория
```bash
git clone <repository-url>
cd telegram-vpn-bot
```

### 2. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 3. Настройка переменных окружения
Скопируйте `.env.example` в `.env` и заполните:

```bash
cp .env.example .env
```

Обязательные переменные:
```env
BOT_TOKEN=your_bot_token_here
XUI_URL=http://your-xui-server:2053
XUI_USERNAME=admin
XUI_PASSWORD=your_password_here
DATABASE_URL=sqlite+aiosqlite:///./vpn_bot.db
ADMIN_IDS=123456789,987654321
VPN_SERVER_ADDRESS=your-server.com
VPN_SERVER_PORT=443
```

### 4. Настройка x-ui

Убедитесь, что в x-ui настроен inbound с протоколом VLESS Reality:
- Протокол: VLESS
- Сеть: TCP
- Безопасность: Reality
- Порт: 443 (или другой)

### 5. Запуск бота
```bash
python main.py
```

## 🏗️ Архитектура проекта

```
telegram-vpn-bot/
├── config.py                 # Конфигурация приложения
├── main.py                   # Главный файл запуска
├── requirements.txt          # Зависимости Python
├── .env.example             # Пример конфигурации
├── database/
│   ├── __init__.py
│   ├── models.py            # SQLAlchemy модели
│   └── database.py          # Настройка БД
├── repositories/
│   ├── __init__.py
│   └── user_repository.py    # Репозитории данных
├── services/
│   ├── __init__.py
│   ├── xui_service.py       # Работа с x-ui API
│   ├── vpn_service.py       # VPN-сервис
│   └── payment_service.py   # Платежи и промокоды
└── handlers/
    ├── __init__.py
    ├── user_handlers.py     # Обработчики пользователей
    └── admin_handlers.py    # Обработчики администраторов
```

## 💰 Тарифные планы

- **1 месяц** - 100₽
- **3 месяца** - 270₽ (экономия 10%)
- **6 месяцев** - 480₽ (экономия 20%)
- **1 год** - 800₽ (экономия 33%)

## 🎁 Типы промокодов

1. **Процентная скидка** - Скидка в процентах от суммы
2. **Фиксированная скидка** - Скидка в рублях
3. **Бонусные дни** - Дополнительные дни к подписке

## 👥 Реферальная программа

- Приглашайте друзей по реферальной ссылке
- Получайте бонус после первой оплаты друга
- Бонус начисляется на баланс

## 🔧 Администрирование

### Основные команды администратора:
- `/admin` - Панель администратора
- Управление платежами
- Создание промокодов
- Просмотр статистики
- Синхронизация с x-ui

### API x-ui

Бот работает с x-ui через REST API:
- Аутентификация по логину/паролю
- Управление клиентами в inbound'ах
- Получение статистики

## 📊 База данных

Используется SQLite с основными таблицами:
- `users` - Пользователи бота
- `vpn_keys` - VPN-ключи
- `payments` - Платежи
- `promocodes` - Промокоды
- `promocode_usages` - Использования промокодов
- `referrals` - Реферальные записи

## 🚀 Развертывание

### Docker (рекомендуется)

1. Создайте `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "main.py"]
```

2. Создайте `docker-compose.yml`:
```yaml
version: '3.8'
services:
  vpn-bot:
    build: .
    restart: unless-stopped
    env_file: .env
    volumes:
      - ./data:/app/data
```

3. Запустите:
```bash
docker-compose up -d
```

### Systemd сервис

Создайте файл `/etc/systemd/system/vpn-bot.service`:

```ini
[Unit]
Description=Telegram VPN Bot
After=network.target

[Service]
Type=simple
User=bot
WorkingDirectory=/path/to/bot
Environment=PATH=/path/to/bot/venv/bin
ExecStart=/path/to/bot/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Запустите сервис:
```bash
sudo systemctl daemon-reload
sudo systemctl enable vpn-bot
sudo systemctl start vpn-bot
```

## 🔒 Безопасность

- Все секреты хранятся в переменных окружения
- Используются безопасные практики работы с API
- Валидация всех входных данных
- Защита от SQL-инъекций через SQLAlchemy

## 🐛 Отладка

Для отладки установите уровень логирования:
```python
logging.basicConfig(level=logging.DEBUG)
```

## 📝 Лицензия

MIT License

## 🆘 Поддержка

При возникновении проблем:
1. Проверьте конфигурацию `.env`
2. Убедитесь, что x-ui доступен по API
3. Проверьте логи бота
4. Проверьте права доступа к файлу БД

---

**Важно:** Перед первым запуском убедитесь, что x-ui настроен и доступен по указанному URL.
