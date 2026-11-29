<div align="center">

# 🎮 G-Blend

**Инструменты для переноса сцен Garry's Mod → Blender**

[![Blender](https://img.shields.io/badge/Blender-4.1%2B-orange?logo=blender&logoColor=white)](https://www.blender.org/)
[![GMod](https://img.shields.io/badge/Garry's%20Mod-required-brightgreen)](https://store.steampowered.com/app/4000/Garrys_Mod/)

*Импортируй сцены, пропы и оружие ARC9 из GMod прямо в Blender — с материалами, Workshop-контентом и полной иерархией.*

[English](README.md) • [Русский](README_RU.md)

</div>

---

## 📦 Что внутри

Репозиторий содержит **два компонента**, которые работают в связке:

| Компонент | Что делает |
|-----------|-----------|
| 🟠 **GMod Scene Importer** *(аддон для Blender)* | Импортирует сцены GMod (JSON) в Blender: пропы, модели, материалы, Workshop-кэш |
| 🟢 **GMod Exporter Addon** *(аддон для GMod)* | Экспортирует сцены GMod в JSON прямо из игры. Поддерживает экспорт по зоне, буфер AdvDupe2, захват ARC9 |

> [!NOTE]
> **Live Link** (синхронизация GMod и Blender в реальном времени) присутствует в коде, но **не входит в этот релиз**. Будет выпущен отдельно в следующем обновлении.

> [!WARNING]
> **Blender 5.3 не поддерживается** — аддон на версии 5.3 не работает. Используй **Blender 4.1 – 5.2**.

---

## ✨ Возможности

### GMod Scene Importer (Blender)
- 📁 Импорт полных GMod-сцен из экспортированных JSON-файлов
- 🔫 Импорт **оружия ARC9** со всеми насадками и правильной иерархией костей
- 🏭 Автоматический **Workshop-кэш** — сканирует `.gma`-файлы и извлекает недостающие модели
- 🎨 Загрузка материалов из папки GMod (VMT → ноды Blender)
- 📸 Поддержка замены камер
- ⚖️ Настройка глобального масштаба и поворота
- 🧩 Поддержка bodygroup
- 🗂️ Поддержка Workshop-контента и отдельных GMA-путей

### GMod Exporter Addon (GMod)
- 📤 Экспорт любой зоны карты в JSON
- 📋 Экспорт через буфер AdvDupe2
- 🔫 Захват рантайма ARC9 (кости, насадки, материалы)
- 🗂️ Встроенный файловый браузер для управления экспортами
- 🧰 Рантайм-инспекторы: анимации, скелет, материалы, attachment-точки, entity

---

## 🗂️ Структура репозитория

```
G-Blend/
├── gmod_scene_importer/     ← Аддон для Blender (устанавливается как .zip)
│   ├── __init__.py
│   ├── operators.py         ← Логика импорта сцен и ARC9
│   ├── operators_cache.py   ← Система кэша Workshop GMA
│   ├── ui.py                ← Все панели: Scene Importer, ARC9 Weapon
│   ├── gma_reader.py
│   ├── utils.py
│   └── SourceIO_adv/        ← Встроенная библиотека SourceIO (MDL/BSP/VTF)
│
└── gmod_exporter_addon/     ← Серверный аддон для GMod
    ├── addon.json
    └── lua/
        ├── autorun/         ← Автозагружаемые скрипты
        ├── arc9_runtime/    ← Модули захвата ARC9
        └── advdupe2/        ← Поддержка буфера AdvDupe2
```

---

## 🚀 Установка

### Шаг 1 — Устанавливаем аддон для GMod

1. Скопируй папку `gmod_exporter_addon` в директорию аддонов GMod:
   ```
   ...\steamapps\common\GarrysMod\garrysmod\addons\gmod_exporter_addon\
   ```
2. Запусти (или перезапусти) Garry's Mod
3. Аддон загружается автоматически — ничего дополнительного делать не нужно

### Шаг 2 — Устанавливаем аддон для Blender

1. Открой **Blender 4.1+**
2. Перейди в **Edit → Preferences → Add-ons → Install...**
3. Выбери папку `gmod_scene_importer` (предварительно упакуй её в `.zip`)
4. Включи **«GMod Scene Importer»** в списке аддонов
5. Панель появится во **3D Viewport → Боковая панель (N) → GMod Tools**

---

## 📖 Подробная инструкция (по шагам)

### 1. Экспорт сцены из Garry's Mod

1. Зайди на любую карту в Garry's Mod и расставь пропы / рэгдоллы / эффекты (или возьми в руки оружие **ARC9**).
2. Открой консоль игры (`~` или `Ё`) и введи нужную команду:

| Команда | Аргументы | Что делает | Куда сохраняет (по умолчанию) |
|---|---|---|---|
| `gmod_scene_export_area` | `[радиус] [имя.json]` | Экспортирует все пропы, рэгдоллы и эффекты в кубе вокруг точки, куда смотрит прицел. По умолчанию радиус = `500` (куб 1000×1000×1000). | `garrysmod/data/gmod_scene_export/gmod_scene_area.json` |
| `gmod_scene_export_look` | `[имя.json]` | Экспортирует **один объект**, на который ты смотришь (вместе со всеми привязанными к нему дочерними пропами/эффектами). | `garrysmod/data/gmod_scene_export/gmod_scene_look.json` |
| `gmod_scene_export_live` | `[имя.json]` | Экспортирует **все** заспавненные игроком пропы на всей карте (без мусора самой карты). | `garrysmod/data/gmod_scene_export/gmod_scene_export.json` |
| `gmod_scene_export_arc9` | `[имя.json]` | Захватывает **оружие ARC9**, которое сейчас у тебя в руках (со всеми обвесами, костями и положением рук). | `garrysmod/data/gmod_scene_export/arc9_runtime_scene.json` |
| `advdupe2_export_clipboard` | `[имя.json]` | Экспортирует всё, что сейчас скопировано в буфер инструмента **AdvDupe2**. | `garrysmod/data/gmod_scene_export/gmod_scene_dupe.json` |
| `advdupe2_export_to_json` | `<имя_файла_дюпа>` | Конвертирует уже сохранённый файл AdvDupe2 (`.txt` из папки `data/advdupe2/`) в JSON для Blender. | `garrysmod/data/gmod_scene_export/...json` |

**Примеры команд для консоли GMod:**
```text
gmod_scene_export_area 1000 my_scene.json
gmod_scene_export_look my_ragdoll.json
gmod_scene_export_arc9 my_ak.json
```
*(Если имя файла не указывать, команда сохранит файл под стандартным именем — просто бери последний созданный `.json` из папки `GarrysMod/garrysmod/data/gmod_scene_export/`).*

---

### 2. Импорт сцены в Blender

1. Открой Blender и нажми `N` во вьюпорте → вкладка **GMod Tools** → панель **GMod Scene Importer**.
2. Заполни поля:
   - **GMod Folder** — укажи путь к корневой папке игры (`...\steamapps\common\GarrysMod\`) или к `GarrysMod\garrysmod\`.
   - **Scene JSON** — выбери `.json` файл из `GarrysMod\garrysmod\data\gmod_scene_export\`.
   - **Workshop Content** *(если есть кастомные модели из мастерской)* — укажи папку `...\steamapps\workshop\content\4000\`.
   - **Cache Storage** — выбери любую пустую папку на диске, куда аддон будет распаковывать модели из `.gma`.
3. Если используешь модели из Workshop, сначала нажми **Scan & Cache GMAs** (достаточно сделать один раз или после установки новых аддонов).
4. Нажми **Import GMod Scene**.

---

### 3. Импорт оружия ARC9 в Blender

1. В GMod возьми нужное оружие **ARC9** в руки и пропиши в консоль:
   ```text
   gmod_scene_export_arc9
   ```
2. В Blender открой панель **ARC9 Weapon Importer** (там же, во вкладке **GMod Tools**).
3. Укажи:
   - **GMod Folder** — путь к папке `GarrysMod`.
   - **Weapon JSON** — путь к файлу из `GarrysMod\garrysmod\data\gmod_scene_export\arc9_runtime_scene.json`.
   - **Cache Storage** — папка кэша (если оружие из Workshop).
   - **Import Hands Model** — включи, если нужны руки игрока вместе с оружием.
4. Нажми **Import ARC9 Weapon**.

---

### 4. Если часть моделей пропала / не загрузилась (Workshop-кэш)

1. Убедись, что указана папка **Cache Storage** и **Workshop Content** (`...\steamapps\workshop\content\4000\`).
2. Нажми **Scan & Cache GMAs** — аддон проиндексирует `.gma`-архивы и при импорте сам вытащит нужные `.mdl` и текстуры.
3. Повтори импорт.

---

## ⚙️ Требования

| Программа | Версия |
|-----------|--------|
| Blender | 4.1 – 5.2 *(на 5.3 не работает)* |
| Garry's Mod | Любая актуальная версия |
| Python | Встроен в Blender (отдельно устанавливать не нужно) |

---

## 🙏 Благодарности

- **SourceIO** — встроенная библиотека для парсинга MDL/BSP/VTF ([SourceIO на GitHub](https://github.com/REDxEYE/SourceIO))
