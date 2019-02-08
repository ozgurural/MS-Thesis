from hurriyetApi import HurriyetApi

import sqlite3
import time

import sqliteOperations
import config

apikey = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
api = HurriyetApi(apikey)
writer = api.searchWriter("Adil")
articles = api.listArticles(42, 3)
searchKeyword = api.search("siber")

print(searchKeyword)

with open('hurriyet.html', 'w', encoding='utf-8') as the_file:
	the_file.write(str(searchKeyword))

try:
    sqliteOperations.createSqliteTable(searchKeyword, "hurriyet")
except BaseException as e:
    config.logger.error("Error on_data: %s" % str(e))
    time.sleep(5)
