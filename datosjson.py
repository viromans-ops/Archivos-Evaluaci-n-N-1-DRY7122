import json

with open("myfile.json", "r") as json_file:
   ourjson = json.load(json_file)

print("El valor del token es: " + ourjson['access_token'])
print("El tiempo restante es: " + str(ourjson['expires_in']) + " segundos")