import json
from cryptography.fernet import Fernet

# 1. Generate a Key for AES encryption
# In a real app, you would save this key securely
key = Fernet.generate_key()
cipher_suite = Fernet(key)

try:
    # 2. Load your Mockaroo data
    with open('MOCK_DATA.json', 'r') as file:
        users = json.load(file)

    print("Reading MOCK_DATA.json...")

    # 3. Encrypt the 'phone_number' for every user
    for user in users:
        original_phone = user['phone_number'].encode() 
        encrypted_phone = cipher_suite.encrypt(original_phone) 
        user['phone_number'] = encrypted_phone.decode() 

    # 4. Save the new secured data
    with open('SECURED_DATA.json', 'w') as file:
        json.dump(users, file, indent=4)

    print("✅ Success! SECURED_DATA.json has been created.")
    print(f"🗝️ Your AES Encryption Key: {key.decode()}")
    print("Keep this key safe! Without it, you can't decrypt the data.")

except FileNotFoundError:
    print("❌ Error: 'MOCK_DATA.json' not found. Make sure the file is in this folder!")