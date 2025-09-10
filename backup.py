# backup.py
# Simple backup program
# Author: Jordan Bailey

import os
import sys
import shutil
import datetime
import backupcfg   # import settings from backupcfg.py
import smtplib

# Load settings from config
backup_destination = backupcfg.BACKUP_DESTINATION
jobs = backupcfg.JOBS
log_file = backupcfg.LOG_FILE

def get_timestamp():
    """Return a timestamp string YYYYMMDD-HHMMSS"""
    return datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

def log(message):
    """Write a message to the log file"""
    with open(log_file, "a") as f:
        f.write(message + "\n")
        
smtp = {"sender": "email",
        "recipient": "email",
        "server": "smtp",
        "port": 587,
        "user": "User", # need to specify a gmail email address with an app password setup
        "password": "Pass"}   # need a gmail app password     

# append all error messages to email and send
def sendEmail(message):

    email = 'To: ' + smtp["recipient"] + '\n' + 'From: ' + smtp["sender"] + '\n' + 'Subject: Backup Error\n\n' + message + '\n'

    # connect to email server and send email
    try:
        smtp_server = smtplib.SMTP(smtp["server"], smtp["port"])
        smtp_server.ehlo()
        smtp_server.starttls()
        smtp_server.ehlo()
        smtp_server.login(smtp["user"], smtp["password"])
        smtp_server.sendmail(smtp["sender"], smtp["recipient"], email)
        smtp_server.close()
    except Exception as e:
        print("ERROR: An error occurred.")


def backup(jobname):
    """Perform the backup for the given job name"""
    if jobname not in jobs:
        print("Job not found:", jobname)
        log(f"FAIL {jobname} - job not in config")
        sendEmail("FAIL - job not in config")
        return

    source = jobs[jobname]["source"]

    if not os.path.exists(source):
        print("Source not found:", source)
        log(f"FAIL {jobname} - source not found")
        sendEmail("FAIL job - source not found")
        return

    timestamp = get_timestamp()

    try:
        if os.path.isfile(source):
            print("copy file.....", source)
            name, ext = os.path.splitext(os.path.basename(source))
            dest_file = os.path.join(backup_destination, f"{name}_{timestamp}{ext}")
            shutil.copy2(source, dest_file)
        else:
            print("copy folder", source)
            name = os.path.basename(source)
            dest_folder = os.path.join(backup_destination, f"{name}_{timestamp}")
            shutil.copytree(source, dest_folder)

        print("Backup successful!")
        log(f"SUCCESS {jobname} - backup completed")

    except Exception as e:
        print("Backup failed:", e)
        log(f"FAIL {jobname} - {e}")
        sendEmail(e)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python backup.py <jobname>")
    else:
        backup(sys.argv[1])
