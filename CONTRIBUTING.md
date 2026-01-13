# 🤝 Contributing to dssamble

Спасибо за интерес к развитию dssamble! Мы рады любому вкладу в проект.

## 📋 Содержание

- [Как начать](#как-начать)
- [Процесс разработки](#процесс-разработки)
- [Стандарты кода](#стандарты-кода)
- [Тестирование](#тестирование)
- [Pull Request процесс](#pull-request-процесс)

## 🚀 Как начать

### 1. Форкните репозиторий

Нажмите кнопку "Fork" вверху страницы GitHub.

### 2. Клонируйте ваш форк

```bash
git clone https://github.com/ваш-username/dssamble.git
cd dssamble
```

### 3. Настройте upstream

```bash
git remote add upstream https://github.com/Dasakami/dssamble.git
```

### 4. Создайте виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate  # Unix
venv\Scripts\activate     # Windows
```

### 5. Установите в режиме разработки

```bash
pip install -e .
pip install -r requirements-dev.txt  # если есть
```

## 💻 Процесс разработки

### Создание новой функции

1. **Создайте ветку от main:**
```bash
git checkout main
git pull upstream main
git checkout -b feature/amazing-feature
```

2. **Внесите изменения**

3. **Добавьте тесты** (если применимо)

4. **Закоммитьте изменения:**
```bash
git add .
git commit -m "feat: add amazing feature"
```

### Типы коммитов

Используйте [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - новая функция
- `fix:` - исправление бага
- `docs:` - изменения в документации
- `style:` - форматирование кода
- `refactor:` - рефакторинг
- `test:` - добавление тестов
- `chore:` - обновление зависимостей и т.д.

**Примеры:**
```bash
git commit -m "feat: add new project template"
git commit -m "fix: resolve file creation bug"
git commit -m "docs: update README with examples"
```

## 📝 Стандарты кода

### Python код

- Следуйте [PEP 8](https://pep8.org/)
- Используйте docstrings для функций и классов
- Максимальная длина строки: 100 символов
- Используйте type hints где возможно

**Пример:**

```python
def create_file(path: str, content: str = "") -> None:
    """
    Создает файл с указанным содержимым
    
    Args:
        path: Путь к файлу
        content: Содержимое файла (по умолчанию пустое)
        
    Raises:
        IOError: Если не удается создать файл
    """
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
```

### Форматирование

Используйте инструменты для форматирования:

```bash
# Black для форматирования
black dssamble/

# isort для сортировки импортов
isort dssamble/

# flake8 для проверки стиля
flake8 dssamble/
```

## 🧪 Тестирование

### Запуск тестов

```bash
# Все тесты
pytest

# С покрытием
pytest --cov=dssamble

# Конкретный файл
pytest tests/test_basic.py
```

### Написание тестов

```python
import pytest
from dssamble.security.basic import ProjectBasic

def test_create_basic_project(tmp_path):
    """Тест создания базового проекта"""
    project_name = "test_project"
    ProjectBasic.create_basic(str(tmp_path / project_name))
    
    assert (tmp_path / project_name / "main.py").exists()
    assert (tmp_path / project_name / "app").exists()
```

## 📤 Pull Request процесс

### 1. Обновите вашу ветку

```bash
git checkout main
git pull upstream main
git checkout feature/amazing-feature
git rebase main
```

### 2. Запушьте изменения

```bash
git push origin feature/amazing-feature
```

### 3. Создайте Pull Request

- Перейдите на GitHub
- Нажмите "New Pull Request"
- Заполните описание:

```markdown
## Описание
Краткое описание изменений

## Тип изменений
- [ ] Новая функция
- [ ] Исправление бага
- [ ] Обновление документации
- [ ] Рефакторинг

## Чеклист
- [ ] Код следует стилю проекта
- [ ] Добавлены тесты
- [ ] Все тесты проходят
- [ ] Обновлена документация
```

### 4. Code Review

- Отвечайте на комментарии
- Вносите необходимые изменения
- Будьте терпеливы и открыты к обсуждению

## 🎯 Приоритетные области для вклада

### Новые типы структур

Добавьте новые типы проектов:
- Django проект
- Flask проект
- Vue.js структура
- Angular структура
- И другие...

### Улучшение существующих шаблонов

- Более детальные структуры
- Дополнительные конфигурационные файлы
- Лучшие best practices

### Документация

- Перевод на другие языки
- Больше примеров использования
- Видео-туториалы
- Статьи в блог

### Тестирование

- Увеличение покрытия тестами
- Интеграционные тесты
- E2E тесты

## 💡 Идеи для вклада

Не знаете с чего начать? Посмотрите:

- [GitHub Issues](https://github.com/Dasakami/dssamble/issues) с меткой `good first issue`
- [GitHub Discussions](https://github.com/Dasakami/dssamble/discussions) для обсуждения идей
- Улучшение существующей документации
- Исправление опечаток

## 🐛 Сообщение об ошибках

При создании issue укажите:

1. **Версия dssamble:** `dssamble --version`
2. **Версия Python:** `python --version`
3. **Операционная система:** Windows/macOS/Linux
4. **Шаги для воспроизведения**
5. **Ожидаемое поведение**
6. **Фактическое поведение**
7. **Скриншоты** (если применимо)

**Шаблон:**

```markdown
## Описание бага
Краткое описание проблемы

## Воспроизведение
1. Шаг 1
2. Шаг 2
3. ...

## Ожидается
Что должно произойти

## Происходит
Что происходит на самом деле

## Окружение
- dssamble версия: 0.1.0
- Python версия: 3.11.0
- ОС: Ubuntu 22.04
```

## 📞 Контакты

- **GitHub Issues:** [Создать issue](https://github.com/Dasakami/dssamble/issues/new)
- **GitHub Discussions:** [Обсуждения](https://github.com/Dasakami/dssamble/discussions)

## 📜 Лицензия

Внося вклад в проект, вы соглашаетесь, что ваш вклад будет лицензирован под MIT License.

---

<div align="center">

**Спасибо за вклад в dssamble! 🎉**

Made with ❤️ by the community

</div>