import urllib.request
import json

url = 'http://localhost:3000/capture'
body = json.dumps({
    'username': 'terminal_test',
    'password': '12345',
    'timestamp': 'test'
}).encode('utf-8')
req = urllib.request.Request(url, data=body, headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req) as resp:
    print(resp.read().decode())
