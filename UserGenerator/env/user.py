""" Module to generate random user"""
import faker
import logging
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parent
logging.basicConfig(filename=BASE_DIR / 'user.log', level=logging.DEBUG)

fake = faker.Faker()

def get_user():
    """generate a single user

    Returns:
        str: user
    """
    logging.info("Generating user")
    return f"{fake.first_name()} {fake.last_name()}"

def get_users(n):
    """generate a list of number
    args:
        n(int): number of user to generate

    Returns:
    list[str]:users
    """
    logging.info(f"generating a list of {n} user.")
    return [get_user() for _ in range(n)]


if __name__ == "__main__":
    user = get_users(n=5)
    print(user)