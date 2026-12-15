# CougarScan

![Social Preview](docs/social_preview.png)

## 📖 О проекте

**CougarScan** — это инструмент статического анализа кода, который помогает разработчикам оценивать состояние исходного кода, выявлять архитектурные проблемы и отслеживать метрики качества.

Проект построен на принципах **Clean Architecture** и разрабатывается по методологии **TDD** (Test-Driven Development) с подходом **BOC** (Behavior-Oriented Coding).

### 🎯 Цели проекта

- 🔍 Анализ структуры кодовой базы
- 📊 Расчет метрик качества кода
- 🔗 Построение графа зависимостей
- 📈 Визуализация архитектурных проблем
- 🌐 Поддержка множества языков программирования

---

## 🏗️ Архитектура

Проект следует принципам **Clean Architecture** (Чистой Архитектуры) Роберта Мартина:

```
┌─────────────────────────────────────────────────────────┐
│              Frameworks & Drivers                       │
│         (CLI, UI, File System, Database)                │
├─────────────────────────────────────────────────────────┤
│              Interface Adapters                         │
│         (Parsers, Exporters, Controllers)               │
├─────────────────────────────────────────────────────────┤
│              Application Business Rules                 │
│              (Use Cases, Services)                      │
├─────────────────────────────────────────────────────────┤
│           Enterprise Business Rules                     │
│              (Domain Entities) ← ТЕКУЩИЙ ЭТАП           │
└─────────────────────────────────────────────────────────┘
```

**Ключевые принципы:**

- 🎯 **Независимость от фреймворков** — ядро не зависит от внешних библиотек
- 🧪 **Тестируемость** — бизнес-правила можно тестировать без UI, БД и веб-сервера
- 🚫 **Независимость от UI** — интерфейс можно заменить без изменения ядра
- 🗄️ **Независимость от БД** — бизнес-правила не знают о хранении данных
- 🔌 **Независимость от внешних агентов** — ядро не зависит от внешних сервисов

---

## 📁 Структура проекта

```
CougarScan/
│
├── project_code/                          # 🎯 Основной код проекта
│   ├── __init__.py
│   │
│   ├── domain/                            # 🧬 Domain Layer (Enterprise Business Rules)
│   │   ├── __init__.py
│   │   ├── enums.py                       # Перечисления ElementType, DependencyType
│   │   ├── location.py                    # Сущность Location
│   │   ├── code_element.py                # Сущность CodeElement
│   │   ├── source_file.py                 # Сущность SourceFile
│   │   ├── dependency.py                  # Сущность Dependency
│   │   └── metric.py                      # Сущность Metric
│   │
│   └── tests/                             # 🧪 Тесты
│       │   __init__.py
│       │
│       └── domain/                        # Тесты для Domain Layer
│           ├── __init__.py
│           ├── test_enums.py
│           ├── test_location.py
│           ├── test_code_element.py
│           ├── test_source_file.py
│           ├── test_dependency.py
│           └── test_metric.py
|
├── View/                                  # 📐 Диаграммы StarUML
│   ├── html-docs/                         # HTML-экспорт диаграмм
│   │   ├── assets/
│   │   ├── contents/
│   │   ├── diagrams/
│   │   └── index.html
│   │
│   └── pdf/
│       └── CougarScan View.pdf            # PDF-версия диаграмм
│
├── docs/                                  # 📄 Документация
│   └── social_preview.png                 # Превью для репозитория
│
|
├── .coveragerc                            # ⚙️ Конфигурация coverage
├── .gitignore                             # Игнорируемые файлы Git
├── coverage_report.txt                    # Текстовый отчёт о покрытии
├── LICENSE                                # 📜 Лицензия
├── README.md                              # 📖 Документация проекта
├── requirements.txt                       # 📦 Зависимости проекта
└── run_tests.bat                          # 🚀 Скрипт запуска тестов (Windows)
```

---

## 🎭 Сущности Domain слоя

### 📍 Location

Позиция элемента в исходном коде.

```python
Location(file_path="/path/to/file.py", line_number=10)
```

**Бизнес-правила:**

- ✅ `file_path` не может быть пустым
- ✅ `line_number` должен быть положительным (> 0)

---

### 🧩 CodeElement

Базовая абстракция для любой структурной единицы кода.

```python
CodeElement(
    name="my_function",
    element_type=ElementType.FUNCTION,
    location=Location(file_path="/path/to/file.py", line_number=10)
)
```

**Бизнес-правила:**

- ✅ `name` не может быть пустым или `None`
- ✅ `element_type` должен быть экземпляром `ElementType`
- ✅ `location` не может быть `None`

---

### 📄 SourceFile

Исходный файл проекта, контейнер для элементов кода.

```python
source_file = SourceFile(path="/path/to/file.py")
source_file.add_element(CodeElement(...))
```

**Бизнес-правила:**

- ✅ `path` не может быть пустым или `None`
- ✅ **Защита от дубликатов**: нельзя добавить элемент с тем же `name` + `type`
- ✅ `get_elements()` возвращает **копию** списка (инкапсуляция)

**Возможности:**

- 🔍 Поиск по имени: `get_element_by_name(name)`
- 🔍 Фильтрация по типу: `get_elements_by_type(ElementType)`
- 🔄 Итерация: `for element in source_file`
- 📏 Поддержка `len()`, `in`

---

### 🔗 Dependency

Связь между двумя элементами кода.

```python
Dependency(
    source=CodeElement(...),
    target=CodeElement(...),
    dependency_type=DependencyType.FUNCTION_CALL
)
```

**Бизнес-правила:**

- ✅ `source` и `target` должны быть `CodeElement`
- ✅ `dependency_type` должен быть экземпляром `DependencyType`
- ✅ **Разрешён self-reference** (рекурсивные зависимости)

**Типы зависимостей:**

- `INHERITANCE` — наследование классов
- `FUNCTION_CALL` — вызов функции или метода
- `IMPORT` — импорт модуля или класса
- `USAGE` — общее использование

---

### 📏 Metric

Измеримая характеристика элемента кода.

```python
Metric(
    name="Cyclomatic Complexity",
    value=5.0,
    target_element=CodeElement(...)
)
```

**Бизнес-правила:**

- ✅ `name` не может быть пустым или `None`
- ✅ `value` должно быть числом (int/float) и >= 0
- ✅ `target_element` должен быть `CodeElement`
- ✅ **Булевы значения запрещены** (метрика — это число, не истина/ложь)

---

## 🚀 Установка и запуск

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск тестов

**Windows:**

```batch
run_tests.bat
```

---

## 🧪 Тестирование и покрытие

### Методология

- **TDD** (Test-Driven Development) — сначала тест, потом реализация
- **BOC** (Behavior-Oriented Coding) — тестируем поведение, а не реализацию
- **100% покрытие** — минимальный порог для Domain слоя

### Требования к покрытию

```ini
show_missing = True
skip_covered = True
fail_under = 99
```

### Текущее покрытие

```
Name                                  Stmts   Miss  Cover   Missing
-------------------------------------------------------------------
project_code\__init__.py                  0      0   100%
project_code\domain\__init__.py           0      0   100%
project_code\domain\code_element.py      38      0   100%
project_code\domain\dependency.py        40      0   100%
project_code\domain\enums.py             15      0   100%
project_code\domain\location.py          26      0   100%
project_code\domain\metric.py            43      0   100%
project_code\domain\source_file.py       65      0   100%
-------------------------------------------------------------------
TOTAL                                   227      0   100%
```
