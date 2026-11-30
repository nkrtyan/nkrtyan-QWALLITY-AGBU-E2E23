import logging

def log_func ():

    logging.basicConfig(

        level=logging.INFO,
        format="%(asctime)s ------- %(levelname)s -------- %(message)s",
        filename="Lesson 33 Env_Selenium/logging.log",
        
        )
    
# Fix, make a function and call in the facebook.py