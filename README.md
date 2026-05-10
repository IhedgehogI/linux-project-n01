# Linux Project N01

Source lab:
- `https://github.com/Mohanad0101/Linux-Project_N01`

This project reproduces the lab as an isolated local stack:
- `flask.lab` dashboard on host port `18100`
- `django.lab` portal on host port `18100`
- `fastapi.lab` API/docs on host port `18100`

The stack runs behind one Nginx reverse proxy and does not touch the existing
host port `80`.

## Structure

- `flask/` Flask dashboard with local scraping demo data
- `django/` Django portal with student/team metadata
- `fastapi/` FastAPI service with docs and JSON endpoints
- `nginx/` server_name-based reverse proxy
- `verify.sh` startup and validation checks

## Commands

```bash
./up.sh
./status.sh
./verify.sh
./down.sh
```

## Browser Targets

- `http://flask.lab:18100/`
- `http://django.lab:18100/`
- `http://fastapi.lab:18100/`
- `http://fastapi.lab:18100/docs`

If you want browser access without `--resolve`, add these entries to
`/etc/hosts` or your desktop OS hosts file:

```text
127.0.0.1 flask.lab
127.0.0.1 django.lab
127.0.0.1 fastapi.lab
```
