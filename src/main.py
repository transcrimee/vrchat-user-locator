import websocket
import json
import requests

def user_locator():
   print("------- Main ------")
   vrc_id = input("Enter User ID: ")
   api_url = f"https://api.vrchat.cloud/api/1/users/{vrc_id}"
   
   response = requests.get(api_url)
   if requests.status_codes == 200:
      user_json = response.json()
      print(f'User {user_data["displayName"]} is currently in world: {user_data["worldId"]}')
   else:
      print('User not found or API request failed')
   print("------- Main ------")


def main():
    options = {"(1: )": "User locator", "(2: )": "test"

    }
    print("------- Main ------")
    for k, v in options.items():
     print(f"{k.strip()}: {v}")
    choice = input("Enter here: ")
    print("------- Main ------")
    if "1" in choice:
       user_locator()

if __name__ == "__main__":
    main()