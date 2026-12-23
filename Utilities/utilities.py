import os

START_SEQ = "\033[90m" #ANSI escape code for gray text
END_SEQ   = "\033[0m"  #ANSI escape code to reset text color

def log(text):
    if os.getenv("DEBUG") == "True":
        print(f"   {START_SEQ}{text}{END_SEQ}")