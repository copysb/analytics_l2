# Лабораторная работа №2

## Описание


---


Для запуска проекта требуется:

- Python `3.12`
- `requests`
- `python-dotenv`
---


## Запуск

Основной файл программы:

```bash
python main.py
```

Рекомендуется запускать скрипт с включённым VPN или прокси.

---

## Входные данные

Скрипт читает отзывы из файла:

```txt
input.csv
```
Также необходим файл .env с ключом от openrouter такого формата
```txt
OPEN_ROUTER_KEY=<key>
````

Пример структуры входного файла можно посмотреть в:

```txt
example.csv
```
```txt
.env.example
```

Ожидаемый формат CSV:

```csv
Rating,Text
5,Some good review text
1,Some bad review text
```


Рейтинг должен находиться в диапазоне:

```txt
1 <= Rating <= 5
```

Текст отзыва может быть пустым. Если поле `Text` пустое, такой отзыв не анализируется и не добавляется в итоговый JSON-файл.

---

## Выходные данные

Результат работы программы сохраняется в JSON-файл.

Для каждого обработанного отзыва формируется объект следующего вида:

```json
{
  "review_tone": "positive",
  "review_theme": "short review theme"
}
```

### Поля выходного JSON

| Поле | Тип | Описание |
|---|---|---|
| `review_tone` | `string` | Тональность отзыва |
| `review_theme` | `string` | Краткое описание основной темы отзыва |

Поле `review_tone` может принимать одно из трёх значений:

```txt
neutral
positive
negative
```

Поле `review_theme` содержит короткое текстовое описание темы отзыва.

---

## Пример выходного JSON
Не смотрите его через `cat`, у меня так русские символы не отображаются почему-то
Также почему-то модели иногда в тему отзыва пишут его тон, скорее всего из-за их бесплатности)
```json
[
  {
    "rating": 5,
    "text": "review_text",
    "analysis": {
      "review_tone": "positive",
      "review_theme": "good customer experience"
    }
  },
  {
    "rating": 1,
    "text": "review_text",
    "analysis": {
      "review_tone": "negative",
      "review_theme": "bad product quality"
    }
  }
]
```

---
