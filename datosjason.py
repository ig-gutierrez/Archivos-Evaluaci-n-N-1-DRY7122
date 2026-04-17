import json

with open('/home/devasc/labs/devnet-src/parsing/myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)

print("El token es:", ourjson['access_token'])
print("Expira en:", ourjson['expires_in'], "segundos")
