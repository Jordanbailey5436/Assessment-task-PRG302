# backupcfg.py
# Backup configuration file
# Author: Jordan Bailey

# Destination folder where all backups will be stored
BACKUP_DESTINATION = r"/home/ec2-user/environment/Assessment/firmware_backup/"

# Jobs with source folders/files to back up
JOBS = {
    "job1": {
        "source": r"/home/ec2-user/environment/Original/"
    },
    # Add more jobs if needed:
    # "job2": {"source": r"C:\path\to\another\folder_or_file"}
}

# Log file will be kept in the backup destination
LOG_FILE = BACKUP_DESTINATION + r"backup.log"
