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

try:
    sqliteOperations.createSqliteTable(data)
except BaseException as e:
    config.logger.error("Error on_data: %s" % str(e))
    time.sleep(5)
