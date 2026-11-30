import os
from facebook import login_test
import logging
import log # FIX, not used


if __name__ == "__main__":

    logging.info("Starting test")
    log.log_func()

    username = os.environ.get("my_username")
    password = os.environ.get("my_pass")

    login_test(username, password)
    logging.info("Login done successfully! ")
    login_test(username, "wrong_password")
    logging.warning("Please enter a valid password.")
    login_test("wrong_username", password)
    logging.warning("Please enter a valid username.")
    login_test("wrong_username", "wrong_password")
    logging.warning("Please enter a valid credentials for username and password.")


    logging.info("Test finished!")
