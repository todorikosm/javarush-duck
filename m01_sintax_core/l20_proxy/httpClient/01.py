import http.client
import json

conn = http.client.HTTPSConnection("jsonplaceholder.typicode.com")

conn.request("GET", "/posts/1")
response = conn.getresponse()

if response.status == 200:
    data = response.read().decode("utf-8")
    data = json.loads(data)
    print(data)
else:
    print(response.status, response.reason)

conn.close()