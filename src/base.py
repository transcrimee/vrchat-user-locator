import vrchatapi

user_id = 'usr_4be0b6a3-626f-469c-b3c7-e37e0074658b'  # Replace with the target user's ID
user = vrchatapi.UserExists(user_id)
if user == True:
    print("alive")
else:
    print("die")    
#if user:
    #print(f'User {user.display_name} is currently in world: {user.world_id}')
#else:
    #print('User not found')
