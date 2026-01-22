import logging
import os
from logging.handlers import RotatingFileHandler

# 1. Create the Logger Identity
logger = logging.getLogger("task_management")
logger.setLevel(logging.DEBUG)  # Capture everything at the root level

# 2. Define Formatters
# Console: Clean and simple
console_formatter = logging.Formatter("%(levelname)s: %(message)s")
# File: Detailed (includes timestamps and file location for debugging)
file_formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
)

# 3. Console Handler (Standard Output)
ch = logging.StreamHandler()
ch.setLevel(logging.INFO)  # Terminal only shows INFO and above
ch.setFormatter(console_formatter)

# 4. Rotating File Handler (Root Folder)
# 'app.log' will be created in the directory where you run the app
log_file_path = os.path.join(os.getcwd(), "app.log")#from pathlib

fh = RotatingFileHandler(
    log_file_path, 
    maxBytes=1024 * 1024 * 1,  # 1 Megabytes per file
    backupCount=2,              # Keep 2 old log files before overwriting
    encoding='utf-8'
)
fh.setLevel(logging.DEBUG)  # File records everything, including DEBUG
fh.setFormatter(file_formatter)

# 5. Add Handlers to Logger
logger.addHandler(ch)
logger.addHandler(fh)