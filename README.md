# SOHO Agent

Русский · [Қазақша](README.kk.md) · [English](README.en.md)

SOHO Agent подключает Codex и локальный Claude Code к вашей школе в SOHO.LMS. В чате можно искать данные и вносить изменения в пределах прав сотрудника и разрешений подключения.

## Навыки

| Навык | Что делает |
| --- | --- |
| [soho-daily](plugins/soho-agent/skills/soho-daily/SKILL.md) | Напишите **SOHO утро**, чтобы проверить и обновить плагин, или **SOHO вечер**, чтобы получить два Markdown-файла со сводкой за день и диагностикой проблем по доступным чатам. |
| [soho-connect](plugins/soho-agent/skills/soho-connect/SKILL.md) | Выбирает школу для текущего чата и показывает, от имени какого сотрудника работает агент. |
| [soho-connection](plugins/soho-agent/skills/soho-connection/SKILL.md) | Показывает ваши подключения к SOHO, их права и сроки действия. Помогает переподключиться. |
| [soho-course-management](plugins/soho-agent/skills/soho-course-management/SKILL.md) | Настраивает курсы, потоки, пакеты, рассрочки, сроки доступа и автоматическое зачисление в группы. |
| [soho-lesson-management](plugins/soho-agent/skills/soho-lesson-management/SKILL.md) | Создаёт черновики уроков с текстом, видео по ссылке, вложениями, встроенными изображениями и тестами. Проверяет порядок блоков и число вопросов, сообщает о предупреждениях при импорте. |
| [soho-client-import](plugins/soho-agent/skills/soho-client-import/SKILL.md) | Проверяет список клиентов на дубли и расхождения в контактах, создаёт аккаунты и связывает учеников с наблюдателями. |
| [soho-graphql](plugins/soho-agent/skills/soho-graphql/SKILL.md) | Ищет данные школы через GraphQL, проверяет запросы и выполняет разрешённые изменения. |

## Быстрый старт

Скопируйте запрос в чат.

```text
Помоги установить SOHO Agent из каталога
https://github.com/procraft/soho-agent-marketplace.git
Уточни, откуда я подключаюсь — из кабинета школы или из Admin.
Для Admin выбери режим поддержки. После входа через soho-connect
проверь, какая школа и какой сотрудник выбраны. Данные не меняй.
```

## Если устанавливаете вручную

- **Codex** — в Plugins добавьте каталог по ссылке выше. Если появятся поля Git ref и Sparse paths, укажите `master` и оставьте пути пустыми. Установите **SOHO Agent** и войдите в SOHO в настройках плагина.
- **Claude Code** — в локальной сессии откройте `/plugin`, добавьте каталог `procraft/soho-agent-marketplace` и установите **SOHO Agent**. Для входа откройте `/mcp` → `plugin:soho-agent:soho`.

Подтвердите доступ на странице SOHO. Не отправляйте пароли и токены в чат. Затем попросите агента выбрать школу через **soho-connect**.

## Что спросить у агента

- «К какой школе я подключён и от чьего имени работаю?»
- «Найди курс по названию и покажи список уроков».
- «Покажи мои подключения к SOHO».

[История изменений](plugins/soho-agent/CHANGELOG.md)
