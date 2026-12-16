# django-asgi-realtime demo chat

A real-time chat built with [django-asgi-realtime](https://github.com/tanrax/django-asgi-realtime) and its JavaScript client, `realtime.js`.

- Rooms (`#lobby`, `#python`, `#django`): every message reaches only the users subscribed to that room.
- Private rooms between two users: only those two can subscribe.
- Presence: who is online in each room.
- Automatic reconnection and recovery of missed messages.
- SQLite as the pub/sub backend. No Channels, no Daphne, no Redis.

## Run it

```sh
docker compose up
```

Open http://localhost:8000/ and log in with one of the demo users. The password is `chat1234` for all of them:

- `ana`
- `bob`
- `eva`

Use a private window (or another browser) for each user.

## Where to look

| File | What it does |
|---|---|
| `chat/realtime.py` | The topics: `ChatRoom` (`chat:<room>`) and `PrivateRoom` (`private:<id>:<id>`), with their authorization and validation |
| `chat/views.py` | Picks the topic for each page |
| `chat/templates/chat/index.html` | The client, using `realtime.js` |
| `project/urls.py` | The WebSocket endpoint at `/realtime/` |
| `project/settings.py` | `PUBSUB` with the SQLite backend |

## Without Docker

```sh
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Create the users with `uv run python manage.py createsuperuser` or from `entrypoint.sh`.

This is a demo: the `SECRET_KEY` is public and `DEBUG` is on. Do not deploy it as is.
