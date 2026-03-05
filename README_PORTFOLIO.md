# 🤖 Telegram VPN Bot | Xray Integration

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Telegram](https://img.shields.io/badge/Telegram-Bot-2CA5E0?style=for-the-badge&logo=telegram)
![Xray](https://img.shields.io/badge/Xray-VLESS%20Reality-00897B?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey?style=for-the-badge&logo=sqlite)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)

Полнофункциональный Telegram-бот для автоматизированной продажи VPN-услуг на базе Xray (x-ui) с протоколом VLESS Reality.

## ✨ Возможности системы

### 🎯 Для пользователей
- 🔑 **Управление VPN-ключами** - создание, просмотр, продление подписок
- 💳 **Автоматизированные платежи** - поддержка различных тарифных планов
- 🎁 **Промокодная система** - процентные, фиксированные скидки, бонусные дни
- 👥 **Реферальная программа** - многоуровневая система бонусов
- 📱 **QR-коды конфигураций** - удобное подключение на всех устройствах
- ⏰ **Умные уведомления** - напоминания об окончании подписки

### 🛠️ Для администраторов
- 📊 **Аналитическая панель** - детальная статистика продаж и пользователей
- 🔄 **API интеграция** - seamless синхронизация с x-ui
- 📢 **Массовые рассылки** - информирование пользователей
- ✅ **Ручное подтверждение** платежей
- 🎯 **Гибкое управление** промокодами и тарифами

## 🏗️ Архитектура

```
telegram-vpn-bot/
├── 📁 handlers/           # Telegram API обработчики
│   ├── user_handlers.py   # Клиентские команды
│   └── admin_handlers.py  # Административные функции
├── 📁 services/           # Бизнес-логика
│   ├── xui_service.py     # Xray API интеграция
│   ├── vpn_service.py     # Управление VPN-ключами
│   └── payment_service.py # Обработка платежей
├── 📁 repositories/       # Работа с данными
│   └── user_repository.py # SQLAlchemy ORM
├── 📁 database/           # Модели данных
│   ├── models.py          # SQLAlchemy модели
│   └── database.py        # Конфигурация БД
├── ⚙️ config.py           # Конфигурация приложения
├── 🐳 Dockerfile          # Контейнеризация
└── 📋 requirements.txt    # Зависимости
```

## 🚀 Технологический стек

**Backend:**
- Python 3.10+ с asyncio
- python-telegram-bot 20.3+
- SQLAlchemy 2.0+ (async)
- Aiosqlite для асинхронной работы с БД

**Интеграции:**
- Xray (x-ui) REST API
- Telegram Bot API
- VLESS Reality протокол

**Деплоймент:**
- Docker & Docker Compose
- Systemd service
- Environment variables конфигурация

## 💰 Монетизация

### Тарифные планы
| Период | Цена | Скидка |
|--------|------|--------|
| 1 месяц | 100₽ | - |
| 3 месяца | 270₽ | 10% |
| 6 месяцев | 480₽ | 20% |
| 1 год | 800₽ | 33% |

### Промокодная система
- **Процентные скидки** - от 5% до 50%
- **Фиксированные скидки** - до 200₽
- **Бонусные дни** - от 7 до 30 дней

## 🛠️ Установка и запуск

### Быстрый старт с Docker

```bash
# Клонирование
git clone https://github.com/yourusername/telegram-vpn-bot.git
cd telegram-vpn-bot

# Конфигурация
cp .env.example .env
# Отредактируйте .env с вашими данными

# Запуск
docker-compose up -d
```

### Ручная установка

```bash
# Python зависимости
pip install -r requirements.txt

# Настройка окружения
cp .env.example .env
# Заполните переменные окружения

# Миграции БД
python reset_db.py

# Запуск бота
python main_simple.py
```

## ⚙️ Конфигурация

Основные переменные окружения:

```env
# Telegram Bot
BOT_TOKEN=your_bot_token_here
ADMIN_IDS=123456789,987654321

# Xray (x-ui) API
XUI_URL=http://your-xui-server:2053
XUI_USERNAME=admin
XUI_PASSWORD=your_password_here

# VPN Конфигурация
VPN_SERVER_ADDRESS=your-server.com
VPN_SERVER_PORT=443

# База данных
DATABASE_URL=sqlite+aiosqlite:///./vpn_bot.db
```

## 📊 База данных

**Основные таблицы:**
- `users` - Профили пользователей Telegram
- `vpn_keys` - VPN-ключи и подписки
- `payments` - История платежей
- `promocodes` - Промокоды и условия
- `referrals` - Реферальные связи

## 🔒 Безопасность

- ✅ Переменные окружения для секретов
- ✅ SQLAlchemy ORM защита от SQL-инъекций
- ✅ Валидация всех входных данных
- ✅ Безопасная работа с Xray API
- ✅ Rate limiting для API запросов

## 📈 Масштабирование

Система готова к:
- 🔄 Горизонтальному масштабированию через Docker
- 📊 Аналитике через PostgreSQL
- 🚀 High-load через Redis кэширование
- ☁️ Облачному деплою на AWS/GCP

## 🐳 Docker Deployment

```yaml
version: '3.8'
services:
  vpn-bot:
    build: .
    restart: unless-stopped
    env_file: .env
    volumes:
      - ./data:/app/data
    networks:
      - vpn-network
      
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: vpn_bot
      POSTGRES_USER: bot
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
```

## 📱 Демонстрация

*[Здесь будут скриншоты интерфейса бота]*

## 🎯 Кейсы использования

- 🏢 **VPN провайдеры** - автоматизация продаж
- 🌐 **Резидентные сервисы** - управление клиентами
- 💼 **SaaS платформы** - интеграция VPN услуг
- 🚀 **Стартапы** - быстрый запуск VPN бизнеса

## 🤝 Вклад в проект

Проект демонстрирует навыки:
- Full Stack разработки на Python
- API интеграции и автоматизации
- Асинхронного программирования
- DevOps практик (Docker, CI/CD)

## 📄 Лицензия

MIT License - свободное использование с указанием авторства

## 👨‍💻 Автор

**Ваше Имя** - Python Backend Developer
- GitHub: [your-username](https://github.com/your-username)
- Telegram: [@your-telegram]
- Email: your.email@example.com

---

⭐ **Поддержите проект звездой** если он был вам полезен!
