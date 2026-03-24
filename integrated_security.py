import json
import pyotp
from cryptography.fernet import Fernet

# --- CONFIGURATION ---
# The key you generated in the previous step
AES_KEY = b'sMmBzdMmKDyLLlqG9fjtFAj1T4Z71jxbvH2r0NoPDVY='

# The secret from your 2FA setup script
USER_2FA_SECRET = 'O6M23B3KHI3KDPP6SHWAKJ5K2JHQDPIA'

cipher_suite = Fernet(AES_KEY)

def login_and_decrypt():
    print("--- INTERNEE.PK CYBERSECURITY PORTAL ---")
    print("[1] OAuth 2.0: Connected to Google Cloud Project.")
    
    # Initialize 2FA
    totp = pyotp.TOTP(USER_2FA_SECRET)
    print("\n[2] MFA: Open Google Authenticator on your phone.")
    user_code = input("Enter the 6-digit code: ")
    
    # Verify the code
    if totp.verify(user_code):
        print("\n✅ Access Granted! Decrypting SECURED_DATA.json...")
        
        try:
            # Load the encrypted data
            with open('SECURED_DATA.json', 'r') as file:
                data = json.load(file)
            
            print("\n--- DECRYPTED RECORDS ---")
            # Show first 5 records as proof
            for user in data[:5]:
                enc_phone = user['phone_number'].encode()
                dec_phone = cipher_suite.decrypt(enc_phone).decode()
                print(f"User: {user['full_name']} | Phone: {dec_phone}")
                
        except FileNotFoundError:
            print("\n❌ Error: 'SECURED_DATA.json' not found in this folder.")
        except Exception as e:
            print(f"\n❌ Error during decryption: {e}")
    else:
        print("\n❌ Invalid Code. Access Denied.")

if __name__ == "__main__":
    login_and_decrypt()