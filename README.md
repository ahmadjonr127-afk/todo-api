# Todo API (FastAPI)

Modulli arxitektura asosida tuzilgan **Todo API** loyihasi (`routers`, `handlers`, `middleware`, `schemas`, `dependencies`, `storage`, `core`).

## Tuzilma

```text
├── .env                  # Muhit o'zgaruvchilari (APP_NAME, APP_VERSION, DEBUG)
├── .env.example          # .env namunasi
├── main.py               # Ilova kirish nuqtasi (FastAPI, middleware, routerlar)
├── requirements.txt      # Kutubxonalar ro'yxati
├── app/
│   ├── core/
│   │   ├── config.py     # Settings va SettingsDep
│   │   └── exceptions.py # Maxsus xatolik sinflari
│   ├── dependencies/
│   │   ├── pagination.py # PaginationParams va PaginationDep
│   │   └── store.py      # TodoStoreDep
│   ├── middleware/
│   │   ├── cors.py       # CORS middleware
│   │   ├── logging.py    # X-Request-ID va so'rovlar logi
│   │   └── timing.py     # X-Process-Time o'lchov middleware
│   ├── schemas/
│   │   ├── common.py     # HealthResponse, ErrorResponse
│   │   ├── info.py       # AppInfoResponse
│   │   └── todo.py       # Todo sxemalari
│   ├── storage/
│   │   └── todo_store.py # Thread-safe xotira saqlagichi
│   ├── handlers/
│   │   ├── error_handlers.py # Global xatolik handlerlari
│   │   ├── info.py           # / va /info handlerlari
│   │   └── todos/            # Har bir vazifa amali uchun alohida handler
│   │       ├── create_todo.py
│   │       ├── delete_todo.py
│   │       ├── get_todo.py
│   │       ├── list_todos.py
│   │       ├── patch_todo.py
│   │       ├── toggle_todo.py
│   │       └── update_todo.py
│   └── routers/
│       ├── info.py       # GET /, GET /info
│       └── todos.py      # /todos (prefix="/todos", tags=["Vazifalar"])
└── tests/                # Pytest testlari
```

## Ishga tushirish

```bash
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload
```

Swagger UI hujjatlari: `http://127.0.0.1:8000/docs`

## Asosiy endpointlar

- `GET /` — Ilova holati
- `GET /info` — Ilova nomi, versiyasi (`APP_VERSION`) va `debug` holati
- `POST /todos` — Yangi vazifa yaratish
- `GET /todos` — Vazifalar ro'yxati (`PaginationDep`: `page`, `limit`, shuningdek `completed`, `priority`, `search`)
- `GET /todos/{todo_id}` — Bitta vazifani olish
- `PUT /todos/{todo_id}` — Vazifani to'liq yangilash
- `PATCH /todos/{todo_id}` — Vazifani qisman yangilash
- `PATCH /todos/{todo_id}/toggle` — Bajarilganlik holatini almashtirish
- `DELETE /todos/{todo_id}` — Vazifani o'chirish

## Testlarni ishga tushirish

```bash
pytest -v
```
# todo-api
