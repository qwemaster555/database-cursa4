# Система учёта жилого фонда (ГЖУ)

Курсовой проект: desktop-приложение на **Python + SQLite + Tkinter** для учёта жилфонда, платежей и отчётов.

**Автор:** Батырев Игнатий, группа **Б23-191-3**

Основа: [zivanv/SQL](https://github.com/zivanv/SQL) — доработана под требования курсовой (сохранение БД, исправление формы жильцов, документация).

## Структура БД

| Таблица | Содержание |
|---------|------------|
| `districts` | Районы, управляющий, телефон |
| `buildings` | Дома, адрес, этажность |
| `apartments` | Квартиры, площадь, коммунальные признаки |
| `residents` | Жильцы (связь 1:N с квартирой) |
| `services` | Услуги и тарифы |
| `payments` | Начисления и оплата |

## Запуск

```bash
pip install -r requirements.txt
python start.py
```

Пересоздать БД с демо-данными:

```bash
python start.py --reset-db
```

Только GUI (если БД уже есть):

```bash
python main.py
```

## Файлы

| Файл | Назначение |
|------|------------|
| `database.py` | Схема SQLite, CRUD, выборки |
| `main.py` | Графический интерфейс |
| `reports.py` | Отчёты (pandas + SQL) |
| `start.py` | Точка входа, опция `--reset-db` |

Файл `ghu_database.db` создаётся локально и **не попадает в git** (см. `.gitignore`).

## GitHub

Репозиторий склонирован с **zivanv/SQL** — **не пушьте** в чужой `origin`. Перед заливкой на свой аккаунт:

```powershell
cd "E:\Образы дисков\zivanv-SQL"
git remote rename origin upstream   # опционально, чтобы сохранить ссылку на образец
git add .
git commit -m "Курсовая: система учёта ГЖУ (Батырев И.А.)"
gh auth login
gh repo create YOUR_USER/ghu-coursework --public --source=. --remote=origin --push
```

Если `upstream` не нужен: `git remote remove origin`, затем `gh repo create ...`.

Замените `YOUR_USER` и имя репозитория на свои.