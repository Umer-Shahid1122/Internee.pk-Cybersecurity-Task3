import pyotp
import qrcode

# 1. This is the secret key unique to the user
# In a real app, this is stored in the database
user_secret = pyotp.random_base32() 
print(f"User's 2FA Secret: {user_secret}")

# 2. Create the provisioning URI (this tells Google Authenticator what to show)
# We use your name and the company name
uri = pyotp.totp.TOTP(user_secret).provisioning_uri(
    name="Umer Shahid", 
    issuer_name="Internee.pk_Assignment"
)

# 3. Generate the QR Code image
qr = qrcode.make(uri)
qr.save("user_2fa_qr.png")

print("✅ Success! 'user_2fa_qr.png' has been created.")
print("Scan this image using the Google Authenticator app on your phone.")