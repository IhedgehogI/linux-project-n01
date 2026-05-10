# Лабораторный проект №1
# Linux Web Server, Nginx Reverse Proxy, Flask, Django и FastAPI

Учебный стенд, в котором один `Nginx` публикует сразу три Python-сервиса по
разным доменным именам: `flask.lab`, `django.lab` и `fastapi.lab`.

---

## Содержание

- 1. Цель работы
- 2. Итоговый результат
- 3. Архитектура стенда
- 4. Требования к среде
- 5. Структура проекта
- 6. Порядок запуска
- 7. Контрольная проверка
- 8. Адреса доступа
- 9. Что показывать на защите
- 10. Типовые ошибки
- 11. Вопросы для защиты
- 12. Исходная лабораторная

---

## 1. Цель работы

После выполнения проекта студент должен уметь:

- понимать роль `Nginx` как входной точки и reverse proxy;
- запускать несколько backend-сервисов за одним веб-сервером;
- разделять сервисы по `server_name`;
- публиковать `Flask`, `Django` и `FastAPI` в одном стенде;
- проверять здоровье сервисов через HTTP endpoints;
- выполнять итоговую проверку не только браузером, но и через `curl`.

Главная идея этой работы: научиться собирать маленький учебный Linux
web-server, который по структуре похож на упрощённый production-стенд.

---

## 2. Итоговый результат

После запуска должны работать:

- `flask.lab` -> Flask dashboard
- `django.lab` -> Django portal
- `fastapi.lab` -> FastAPI service
- `fastapi.lab/docs` -> Swagger/OpenAPI документация

Все три сервиса доступны через один `Nginx`, но публикуются как разные сайты
по разным доменным именам.

---

## 3. Архитектура стенда

```mermaid
flowchart LR
    Browser[Browser or curl] --> Nginx[Nginx :18100]
    Nginx -->|Host flask.lab| Flask[Flask :5000]
    Nginx -->|Host django.lab| Django[Django :8001]
    Nginx -->|Host fastapi.lab| FastAPI[FastAPI :8002]
```

Смысл схемы:

- клиент обращается к одному входному порту;
- `Nginx` читает доменное имя из заголовка `Host`;
- запрос передаётся в нужный backend;
- backend отвечает через `Nginx`, а не напрямую наружу.

---

## 4. Требования к среде

Для локальной работы в этой версии проекта используются:

- Linux-хост;
- `Docker`;
- `Docker Compose`;
- локальная запись доменов в `hosts` или `curl --resolve`.

Проект уже адаптирован под изолированные хостовые порты и не требует
использования системного порта `80`.

---

## 5. Структура проекта

```text
flask/
  app.py
  templates/
  data/
django/
  config/
  portal/
fastapi/
  app.py
nginx/
  conf.d/
verify.sh
up.sh
status.sh
down.sh
```

Назначение каталогов:

- `flask/` -> dashboard и данные для демонстрации scraping-подхода;
- `django/` -> отдельный portal-сервис;
- `fastapi/` -> API и Swagger docs;
- `nginx/` -> конфигурация reverse proxy;
- `verify.sh` -> автоматическая контрольная проверка;
- `up.sh` -> запуск стенда и ожидание healthy-состояния.

---

## 6. Порядок запуска

### Шаг 1. Поднять стенд

```bash
./up.sh
```

### Шаг 2. Посмотреть состояние контейнеров

```bash
./status.sh
```

### Шаг 3. Выполнить итоговую проверку

```bash
./verify.sh
```

### Шаг 4. Остановить стенд

```bash
./down.sh
```

---

## 7. Контрольная проверка

Команда:

```bash
./verify.sh
```

Проверяется:

- главная страница `flask.lab`;
- health endpoint у Flask;
- health endpoint у Django;
- health endpoint у FastAPI;
- JSON endpoint `/api/student` у FastAPI;
- наличие Swagger UI у FastAPI.

Ожидаемый результат:

```text
verify=ok project=01-linux-project-n01 port=18100
```

---

## 8. Адреса доступа

Локальные адреса:

- `http://flask.lab:18100/`
- `http://django.lab:18100/`
- `http://fastapi.lab:18100/`
- `http://fastapi.lab:18100/docs`

Если браузер не знает эти имена, добавьте в `hosts`:

```text
127.0.0.1 flask.lab
127.0.0.1 django.lab
127.0.0.1 fastapi.lab
```

---

## 9. Что показывать на защите

Минимальный набор доказательств:

- вывод `./status.sh`;
- открытая страница `flask.lab`;
- открытая страница `django.lab`;
- открытая страница `fastapi.lab/docs`;
- успешный вывод `./verify.sh`;
- пример ответа `curl` для одного из health endpoints.

---

## 10. Типовые ошибки

### Сайт не открывается

Проверьте:

- запущен ли стенд через `./up.sh`;
- добавлены ли записи в `hosts`;
- свободен ли хостовый порт `18100`.

### Один из backend-сервисов unhealthy

Проверьте:

- `./status.sh`;
- логи контейнера через `docker compose logs`;
- корректность health endpoint.

### Открывается не тот сервис

Причина обычно в неверном `Host` header или в отсутствии локального доменного
разрешения.

---

## 11. Вопросы для защиты

- Что делает `server_name` в `Nginx`?
- Зачем нужен reverse proxy?
- Чем `Flask`, `Django` и `FastAPI` отличаются по роли в этом стенде?
- Почему несколько сервисов удобно публиковать через один `Nginx`?
- Зачем в этой работе нужны health checks?

---

## 12. Исходная лабораторная

- `https://github.com/Mohanad0101/Linux-Project_N01`

