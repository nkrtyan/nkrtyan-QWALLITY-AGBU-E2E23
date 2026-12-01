from dotenv import load_dotenv
from dotenv import set_key
import os

load_dotenv() 

print(os.getenv("api_key"))

set_key(".env","api_key","new_value")

load_dotenv(override=True)

print(os.getenv("api_key"))
