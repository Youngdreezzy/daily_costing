import os
import sys
import time
import threading
import webbrowser

# ─── Path setup ───────────────────────────────────────────────
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
    sys.path.insert(0, sys._MEIPASS)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, BASE_DIR)

# ─── Django setup ─────────────────────────────────────────────
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings') 

import django
django.setup()

# ─── Auto-migrate on first launch ─────────────────────────────
from django.core.management import call_command
call_command('migrate', verbosity=0)

# ─── Start server in background ───────────────────────────────
HOST = '127.0.0.1'
PORT = 8000

def start_server():
    from waitress import serve
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    serve(application, host=HOST, port=PORT)

threading.Thread(target=start_server, daemon=True).start()

# ─── Open browser after server starts ─────────────────────────
time.sleep(2)
webbrowser.open(f'http://{HOST}:{PORT}')

# ─── Keep app alive ───────────────────────────────────────────
while True:
    time.sleep(1)