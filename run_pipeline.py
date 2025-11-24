import schedule
import time
import os

def run_pipeline():
    print("Starting pipeline...")
    os.system("python ingest.py")
    os.system("python train.py")
    os.system("python main.py")  # optional if predictions are part of pipeline
    print("Pipeline finished.")

# Schedule to run every day at 08:00 AM
schedule.every().day.at("08:00").do(run_pipeline)

print("Scheduler started. Waiting for scheduled time...")
while True:
    schedule.run_pending()
    time.sleep(60)  # wait 1 minute before checking again
