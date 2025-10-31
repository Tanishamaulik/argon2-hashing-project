# 🛡️ Secure Password Hashing Demonstrator (Argon2id)

This project is a dedicated demonstration of **Blue Team (Defense) principles** focused on protecting sensitive data stored in a database. It shows how modern applications secure user passwords against hackers who have stolen the database (offline cracking).

## ⚙️ Core Defense: Argon2id (Key Derivation Function - KDF)

This script uses Argon2id, which is the current industry gold standard recommended for secure password storage.

### Why Argon2 Defeats Hackers

* **Time & Memory Hardening:** Argon2 is designed to be **intentionally slow and resource-intensive**. This forces hackers who steal the hash to spend years, rather than days, trying to crack the passwords.
* **Automatic Salting:** The script demonstrates how Argon2 generates a unique, random **salt** for every password. This means the same password input generates a *different* hash every time, defeating **rainbow table attacks**.

## 🚀 How to Run the Demonstration

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/Tanishamaulik/argon2-hashing-project.git](https://github.com/Tanishamaulik/argon2-hashing-project.git)
    ```
2.  **Navigate to the folder:**
    ```bash
    cd argon2-hashing-project
    ```
3.  **Install the Library:** Install the Python dependency needed for Argon2:
    ```bash
    python -m pip install passlib[argon2]
    ```
4.  **Execute the Script:** Run the file to see the hashing and verification process:
    ```bash
    python secure_hasher.py
    ```

## 💻 Technology Used

* **Language:** Python 3
* **Library:** `passlib`
* **Algorithm:** Argon2id
