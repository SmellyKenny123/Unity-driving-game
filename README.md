# Unity-driving-game

This repository contains a Unity WebGL build.

## Local testing

Do not open `index.html` directly with the `file://` protocol. Unity WebGL builds must be served over HTTP so that compressed assets load correctly.

Use the bundled local server to ensure Brotli-compressed files are served with the correct HTTP headers:

```bash
python3 server.py
```

Then open:

```text
http://127.0.0.1:8000/
```

If port `8000` is already in use, start the server on another port:

```bash
python3 server.py 8001
```

## Hosting notes

The build includes `.br` compressed assets. If you deploy to a web server, make sure the server sends `Content-Encoding: br` for `.br` files and the correct `Content-Type` for the underlying assets.

An Apache `.htaccess` helper file is included for common configurations.
