# run.py
import os
import signal
import threading
import time
from werkzeug.serving import make_server
from app import create_app

HOST = os.getenv('HOST', '0.0.0.0')
PORT = int(os.getenv('PORT', 5000))

app = create_app()

class ServerThread(threading.Thread):
    def __init__(self, app, host='0.0.0.0', port=5000):
        super().__init__()
        self._srv = make_server(host, port, app)
        self._ctx = app.app_context()
        self._ctx.push()

    def run(self):
        print(f"Starting server on {HOST}:{PORT}")
        try:
            self._srv.serve_forever()
        except Exception as e:
            print("Server exception:", e)

    def shutdown(self):
        print("Shutting down server...")
        self._srv.shutdown()

server = ServerThread(app, HOST, PORT)

def handle_signal(signum, frame):
    print(f"Received signal {signum}, initiating graceful shutdown...")
    server.shutdown()

if __name__ == '__main__':
    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)

    server.start()

    try:
        while server.is_alive():
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("KeyboardInterrupt received, shutting down.")
        server.shutdown()
    server.join()
    print("Server stopped.")
