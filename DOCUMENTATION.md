# 📖 Документация dssamble

<div align="center">

**Полное руководство по использованию CLI инструмента для генерации структуры проектов**

[Быстрый старт](#быстрый-старт) • [Команды](#команды) • [Типы структур](#типы-структур) • [Примеры](#примеры-использования) • [FAQ](#faq)

</div>

---

## Содержание

1. [Введение](#введение)
2. [Установка](#установка)
3. [Быстрый старт](#быстрый-старт)
4. [Команды](#команды)
5. [Типы структур](#типы-структур)
6. [Примеры использования](#примеры-использования)
7. [Продвинутое использование](#продвинутое-использование)
8. [FAQ](#faq)
9. [Troubleshooting](#troubleshooting)

---

## Введение

**dssamble** - это мощный CLI инструмент для автоматической генерации структуры проектов. Он помогает разработчикам экономить время на создании стандартной структуры файлов и папок для новых проектов.

### Зачем использовать dssamble?

- ⏱️ **Экономия времени**: создание проекта за секунды вместо минут
- 📁 **Стандартизация**: единообразная структура для всех проектов
- 🎯 **Лучшие практики**: готовые конфигурации следуют best practices
- 🔧 **Гибкость**: легко адаптировать под свои нужды

---

## Установка

### Требования

- Python 3.10 или выше
- pip (менеджер пакетов Python)

### Установка через pip

```bash
pip install dssamble
```

### Установка из исходников

```bash
# Клонируем репозиторий
git clone https://github.com/Dasakami/dssamble.git
cd dssamble

# Устанавливаем в режиме разработки
pip install -e .
```

### Проверка установки

```bash
# Проверка версии
dssamble --version

# Вывод справки
dssamble --help
```

---

## Быстрый старт

### Создание первого проекта

```bash
# 1. Создаем базовый FastAPI проект
dssamble create basic my_first_api

# 2. Переходим в папку проекта
cd my_first_api

# 3. Устанавливаем зависимости
pip install -r requirements.txt

# 4. Запускаем сервер
uvicorn main:app --reload
```

Готово! Ваш API запущен на http://localhost:8000

### Создание fullstack приложения

```bash
# 1. Создаем fullstack проект
dssamble create fullstack my_webapp

# 2. Запускаем backend
cd my_webapp/backend
pip install -r requirements.txt
uvicorn main:app --reload

# 3. В новом терминале запускаем frontend
cd my_webapp/frontend
npm install
npm start
```

---

## Команды

### `dssamble create`

Создает структуру проекта выбранного типа.

#### Синтаксис

```bash
dssamble create [OPTIONS] TYPE NAME
```

#### Аргументы

- `TYPE` - Тип структуры проекта (`basic` или `fullstack`)
- `NAME` - Имя проекта (будет создана папка с этим именем)

#### Опции

- `--force, -f` - Перезаписать существующую папку с таким именем

#### Примеры

```bash
# Создать базовый проект
dssamble create basic my_api

# Создать fullstack проект
dssamble create fullstack my_app

# Перезаписать существующий проект
dssamble create basic my_api --force
```

#### Что создается?

**Для basic:**
- Структура папок (app, module, services, test)
- main.py с настроенным FastAPI
- requirements.txt с зависимостями
- .gitignore
- README.md

**Для fullstack:**
- Backend структура (FastAPI)
- Frontend структура (React)
- Конфигурационные файлы для обеих частей
- README с инструкциями

---

### `dssamble createfiles`

Массовое создание файлов и папок.

#### Синтаксис

```bash
dssamble createfiles FILE1 [FILE2 FILE3 ...]
```

#### Аргументы

- `FILE` - Путь к файлу (можно указать несколько)

#### Особенности

- Автоматически создает все промежуточные папки
- Поддерживает вложенные структуры
- Добавляет шаблонное содержимое в зависимости от типа файла

#### Примеры

```bash
# Создать один файл
dssamble createfiles main.py

# Создать несколько файлов
dssamble createfiles main.py config.py utils.py

# Создать файлы в папках (папки создаются автоматически)
dssamble createfiles src/main.py tests/test_main.py

# Сложная структура
dssamble createfiles \
  app/api/routes.py \
  app/core/config.py \
  app/db/models.py \
  app/schemas/user.py \
  tests/test_api.py
```

#### Поддерживаемые шаблоны

Команда автоматически добавляет базовое содержимое для файлов:

| Расширение | Шаблон |
|-----------|--------|
| `.py` | Docstring с именем модуля |
| `.js`, `.jsx` | JSDoc комментарий + импорты для React |
| `.ts`, `.tsx` | TypeScript комментарий + типы |
| `.css` | CSS комментарий |
| `.html` | HTML5 шаблон |
| `.md` | Заголовок |
| `.json` | Пустой объект |
| `.yaml`, `.yml` | YAML комментарий |
| `.env` | Комментарий для переменных окружения |

---

### `dssamble info`

Показывает информацию о доступных типах структур.

#### Синтаксис

```bash
dssamble info
```

#### Пример вывода

```
╔══════════════════════════════════════════════════════════════╗
║                  DSSAMBLE - Типы структур                    ║
╚══════════════════════════════════════════════════════════════╝

📦 BASIC - Базовая структура FastAPI проекта
   ...
```

---

## Типы структур

### 📦 Basic

Базовая структура для FastAPI проектов.

#### Когда использовать?

- REST API приложения
- Микросервисы
- Backend для мобильных приложений
- Быстрые прототипы

#### Структура

```
my_project/
├── app/              # Основной код приложения
│   └── __init__.py
├── module/           # Переиспользуемые модули
│   └── __init__.py
├── services/         # Бизнес-логика
│   └── __init__.py
├── test/             # Тесты
│   └── __init__.py
├── main.py           # Точка входа FastAPI
├── requirements.txt  # Зависимости
├── .gitignore
└── README.md
```

#### Зависимости

- `fastapi` - веб-фреймворк
- `uvicorn` - ASGI сервер
- `pydantic` - валидация данных
- `python-dotenv` - работа с .env файлами

#### Начало работы

```bash
cd my_project
pip install -r requirements.txt
uvicorn main:app --reload
```

API будет доступен на:
- http://localhost:8000 - основной эндпоинт
- http://localhost:8000/docs - Swagger документация
- http://localhost:8000/redoc - ReDoc документация

---

### 🌐 Fullstack

Полноценное fullstack приложение с backend на FastAPI и frontend на React.

#### Когда использовать?

- Веб-приложения
- SPA (Single Page Application)
- Административные панели
- Проекты с разделением на client и server

#### Структура

```
my_webapp/
├── backend/
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── core/        # Основные конфиги
│   │   ├── models/      # Модели БД
│   │   ├── schemas/     # Pydantic схемы
│   │   └── __init__.py
│   ├── test/
│   │   └── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
│
└── frontend/
    ├── public/
    ├── src/
    │   ├── components/  # React компоненты
    │   ├── pages/       # Страницы
    │   └── assets/      # Статические файлы
    ├── package.json
    └── README.md
```

#### Backend зависимости

- `fastapi` - веб-фреймворк
- `uvicorn` - ASGI сервер
- `pydantic` - валидация
- `sqlalchemy` - ORM
- `python-jose` - JWT аутентификация
- `passlib` - хеширование паролей

#### Frontend зависимости

- `react` - UI библиотека
- `react-dom` - рендеринг React
- `axios` - HTTP клиент

#### Начало работы

**Backend:**
```bash
cd my_webapp/backend
pip install -r requirements.txt
cp .env.example .env  # Настройте переменные окружения
uvicorn main:app --reload
```

Backend: http://localhost:8000

**Frontend:**
```bash
cd my_webapp/frontend
npm install
npm start
```

Frontend: http://localhost:3000

---

## Примеры использования

### Пример 1: REST API для блога

```bash
# Создаем базовый проект
dssamble create basic blog_api

cd blog_api

# Добавляем структуру для блога
dssamble createfiles \
  app/models/post.py \
  app/models/user.py \
  app/models/comment.py \
  app/routes/posts.py \
  app/routes/users.py \
  app/routes/comments.py \
  app/schemas/post.py \
  app/schemas/user.py \
  app/database.py \
  app/config.py

# Устанавливаем зависимости
pip install -r requirements.txt
```

### Пример 2: Микросервис с авторизацией

```bash
# Создаем проект
dssamble create basic auth_service

cd auth_service

# Добавляем структуру аутентификации
dssamble createfiles \
  app/core/security.py \
  app/core/config.py \
  app/api/auth.py \
  app/api/users.py \
  app/models/user.py \
  app/schemas/token.py \
  app/schemas/user.py \
  app/db/session.py \
  test/test_auth.py

# Устанавливаем дополнительные зависимости
pip install -r requirements.txt
pip install python-jose[cryptography] passlib[bcrypt]
```

### Пример 3: E-commerce платформа

```bash
# Создаем fullstack проект
dssamble create fullstack eshop

cd eshop

# Backend структура
cd backend
dssamble createfiles \
  app/api/products.py \
  app/api/orders.py \
  app/api/cart.py \
  app/models/product.py \
  app/models/order.py \
  app/models/cart.py \
  app/schemas/product.py \
  app/schemas/order.py

# Frontend структура
cd ../frontend
dssamble createfiles \
  src/pages/Home.jsx \
  src/pages/Products.jsx \
  src/pages/Cart.jsx \
  src/components/ProductCard.jsx \
  src/components/Navbar.jsx \
  src/services/api.js
```

### Пример 4: Data Science проект

```bash
# Создаем базовый проект
dssamble create basic ml_project

cd ml_project

# Структура для ML
dssamble createfiles \
  app/models/predictor.py \
  app/api/predict.py \
  services/data_processor.py \
  services/model_loader.py \
  module/utils.py \
  module/validators.py \
  test/test_predictor.py \
  notebooks/exploration.ipynb \
  data/README.md

# Добавляем ML зависимости
echo "scikit-learn==1.3.0
pandas==2.0.0
numpy==1.24.0" >> requirements.txt
```

---

## Продвинутое использование

### Интеграция с Git

```bash
# Создаем проект
dssamble create basic my_api

cd my_api

# Инициализируем git
git init
git add .
git commit -m "Initial commit from dssamble"

# Добавляем remote
git remote add origin https://github.com/username/my_api.git
git push -u origin main
```

### Docker интеграция

После создания проекта добавьте Dockerfile:

**Для basic проекта:**

```bash
cd my_api
dssamble createfiles Dockerfile docker-compose.yml
```

Затем отредактируйте `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### CI/CD настройка

Добавьте GitHub Actions:

```bash
dssamble createfiles \
  .github/workflows/test.yml \
  .github/workflows/deploy.yml
```

### Автоматизация с Makefile

```bash
dssamble createfiles Makefile

# Добавьте в Makefile:
# .PHONY: install run test
# 
# install:
# 	pip install -r requirements.txt
# 
# run:
# 	uvicorn main:app --reload
# 
# test:
# 	pytest
```

---

## FAQ

### Вопрос: Можно ли создать свой тип структуры?

**Ответ:** Да! Вы можете форкнуть проект и добавить свой генератор в папку `security/`. Следуйте примеру существующих генераторов (`basic.py`, `fullstack.py`).

### Вопрос: Поддерживается ли Windows?

**Ответ:** Да, dssamble полностью совместим с Windows, macOS и Linux.

### Вопрос: Можно ли изменить шаблон создаваемых файлов?

**Ответ:** Да, вы можете модифицировать функцию `_get_template_content` в файле `security/createfiles.py`.

### Вопрос: Что делать если папка с проектом уже существует?

**Ответ:** Используйте флаг `--force`:
```bash
dssamble create basic my_project --force
```

### Вопрос: Как обновить dssamble до последней версии?

**Ответ:**
```bash
pip install --upgrade dssamble
```

---

## Troubleshooting

### Проблема: Команда `dssamble` не найдена

**Решение:**
```bash
# Убедитесь что пакет установлен
pip show dssamble

# Переустановите если нужно
pip install --force-reinstall dssamble

# Проверьте PATH
which dssamble  # Unix
where dssamble  # Windows
```

### Проблема: Ошибка при создании файлов

**Решение:**
1. Проверьте права доступа к директории
2. Убедитесь что путь не содержит недопустимых символов
3. Запустите с правами администратора (если требуется)

### Проблема: ModuleNotFoundError при импорте

**Решение:**
```bash
# Убедитесь что вы в правильной директории
cd my_project

# Активируйте виртуальное окружение если используете
source venv/bin/activate  # Unix
venv\Scripts\activate     # Windows

# Установите зависимости
pip install -r requirements.txt
```

### Проблема: Порт 8000 уже занят

**Решение:**
```bash
# Используйте другой порт
uvicorn main:app --port 8001

# Или найдите и остановите процесс
lsof -ti:8000 | xargs kill  # Unix
netstat -ano | findstr :8000  # Windows
```

---

## Поддержка и контакты

- 🐛 **Баги и проблемы**: [GitHub Issues](https://github.com/Dasakami/dssamble/issues)
- 💡 **Предложения**: [GitHub Discussions](https://github.com/Dasakami/dssamble/discussions)
- 📧 **Email**: создайте issue на GitHub
- ⭐ **Нравится проект?**: Поставьте звезду на [GitHub](https://github.com/Dasakami/dssamble)

---

<div align="center">

**Made with ❤️ by [Dan](https://github.com/Dasakami)**

[⬆ Наверх](#-документация-dssamble)

</div>