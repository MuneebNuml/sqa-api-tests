import csv
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

HERE = Path(__file__).parent
PAGE = (HERE / "login.html").resolve().as_uri()


def read_rows():
    """Read every row of login_data.csv as a dictionary."""
    with open(HERE / "login_data.csv", newline="") as f:
        return list(csv.DictReader(f))


ROWS = read_rows()

@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()

@pytest.mark.parametrize("row", ROWS, ids=[r["test_id"] for r in ROWS])
def test_login(driver, row):
    driver.get(PAGE)
    driver.find_element(By.ID, "username").send_keys(row["username"])
    driver.find_element(By.ID, "password").send_keys(row["password"])
    driver.find_element(By.ID, "login-btn").click()
    actual = driver.find_element(By.ID, "msg").text
    assert actual == row["expected"]
