import signal
import threading
import logging

shutdown_event = threading.Event()

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] [%(levelname)s] %(message)s'
    )

def setup_signal_handlers():
    def handle_signal(signum, frame):
        logging.info("Received shutdown signal. Finishing current job...")
        shutdown_event.set()

    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)
