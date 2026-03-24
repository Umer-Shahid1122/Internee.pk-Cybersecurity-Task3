# 🛡️ Assignment 3: Multi-Layered Security Pipeline

## 📌 Project Overview
This project demonstrates a **Defense-in-Depth** security architecture. By layering three distinct security protocols, I’ve built a system where data remains protected even if one layer is compromised.

---

## 🛠️ Implementation Phases

### Phase 1: Data Generation & Cloud Infrastructure
I started by creating a realistic dataset and setting up the identity provider on **Google Cloud Platform**.

* **Mock Data Generation:** Defined a schema for PII (Personally Identifiable Information).
  ![Mockaroo Schema](Screenshots/1.png)
* **Google Cloud Setup:** Created the "Internee-Security-Auth" project and configured OAuth.
  ![OAuth Setup](Screenshots/6.png)
* **Identity Handshake:** Generated the **OAuth 2.0 Client ID**.
  ![Client ID](Screenshots/7.png)

### Phase 2: Security Logic (MFA & Encryption)
I developed Python scripts to handle the "Something you Have" (MFA) and "Confidentiality" (AES) factors.

* **AES-256 Encryption:** Used the `cryptography` library to scramble the JSON data.
  ![Encryption Process](Screenshots/2.png)
* **2FA Provisioning:** Generated a unique TOTP secret and a QR code for mobile synchronization.
  ![2FA Setup](Screenshots/4.png)

### Phase 3: Final Integration & Verification
The `integrated_security.py` script requires a valid 6-digit code before decryption.

* **Physical Device Sync:** Proved the connection with **Google Authenticator**.
  ![Mobile MFA](Screenshots/5.jpg)
* **Access Granted:** Upon entering the correct code, the system decrypted the records.
  ![Final Decryption](Screenshots/8.png)

---

## 📊 Security Summary
| Layer | Tech Used | Security Goal |
| :--- | :--- | :--- |
| **Identity** | Google OAuth 2.0 | Federated Authentication |
| **Possession** | pyotp / TOTP | Multi-Factor Authentication (MFA) |
| **Confidentiality** | AES-256 (Fernet) | Data Encryption at Rest |

---

## 📂 Repository Structure
```text
Assignment_03/
├── integrated_security.py   # The Main Controller
├── encrypt_data.py          # AES Encryption Script
├── setup_2fa.py             # 2FA Secret & QR Generator
├── SECURED_DATA.json        # The Encrypted "Vault"
└── Screenshots/             # Evidence of Completion