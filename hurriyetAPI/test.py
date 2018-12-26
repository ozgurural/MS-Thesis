from hurriyetApi import HurriyetApi

apikey = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
api = HurriyetApi(apikey)
writer = api.searchWriter("Adil")
articles = api.listArticles(42, 3)
searchKeyword = api.search("siber")

print(searchKeyword)

with open('hurriyet.html', 'w', encoding='utf-8') as the_file:
	the_file.write(str(searchKeyword))
