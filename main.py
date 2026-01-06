import requests
import selectorlib
from send_email import Email
import time
import sqlite3

URL = "https://programmer100.pythonanywhere.com/tours/"
# Headers helps this program to run as browser
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}


class Event:
    def scrape(self, url):
        response = requests.get(url, headers=HEADERS)
        source = response.text
        return source

    def extract(self, source):
        extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
        value = extractor.extract(source)["tours"]
        return value


class Database:
    def __init__(self, database_path):
        self.connection = sqlite3.connect(database_path)

    def store(self, extracted):
        # To write in txt file
        """with open("data.txt", "a") as file:  # "a" means append
            file.write(extracted + "\n")"""
        # Convert into list
        row = extracted.split(",")
        row = [item.strip() for item in row]

        cursor = self.connection.cursor()
        cursor.execute("INSERT INTO events VALUES(?,?,?)", row)
        self.connection.commit()

    def read(self, extracted):
        # To read from txt file
        """with open("data.txt", "r") as file:
            return file.read()"""
        row = extracted.split(",")
        row = [item.strip() for item in row]
        bands, city, date = row

        cursor = self.connection.cursor()
        cursor.execute("SELECT* FROM events WHERE bands=? AND city=? AND date=?",
                       (bands, city, date))
        rows = cursor.fetchall()
        print(rows)
        return rows


if __name__ == "__main__":
    while True:
        event = Event()
        scraped = event.scrape(URL)
        extracted = event.extract(scraped)
        print(extracted)

        if extracted != "No upcoming tours":
            database = Database(database_path="data.db")
            row = database.read(extracted)
            if not row:
                database.store(extracted)
                email = Email()
                email.send(extracted)
            time.sleep(2)
