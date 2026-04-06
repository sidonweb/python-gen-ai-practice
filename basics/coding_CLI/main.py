from openai import OpenAI
from dotenv import load_dotenv
import requests
import json

load_dotenv()
client = OpenAI()

# ---------------- TOOL ----------------

def cli_command(command):
    # do something
    return "output of the command"