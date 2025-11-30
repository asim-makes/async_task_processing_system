import json
import logging
from sqs_client import get_message, delete_message
from processor import process_job
from dynamodb_client import update_status
from utils import setup_logging, setup_signal_handlers, shutdown_event

def main():
    setup_logging()
    setup_signal_handlers()

    logging.info("Worker service started. Waiting for jobs...")

    while not shutdown_event.is_set():
        msg = get_message()
        if not msg:
            continue

        body = json.loads(msg["Body"])
        job_id = body["job_id"]
        payload = body["payload"]

        logging.info(f"Received job {job_id}")

        try:
            update_status(job_id, "IN_PROGRESS")
            process_job(job_id, payload)
            delete_message(msg["ReceiptHandle"])

        except Exception as e:
            logging.error(f"Job {job_id} failed: {e}")
            update_status(job_id, "FAILED")

    logging.info("Worker shutdown complete.")

if __name__ == "__main__":
    main()
