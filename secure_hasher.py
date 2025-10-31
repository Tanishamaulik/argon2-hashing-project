from passlib.context import CryptContext

# --- Argon2 Context Configuration ---
# CryptContext defines the default hashing algorithm and settings
# Argon2id is the current industry gold standard recommended for password storage.
pwd_context = CryptContext(
    schemes=["argon2"],
    default="argon2",
    # We specify hash parameters here (time cost, memory cost, parallelism)
    # These parameters make the hash intentionally SLOW to calculate,
    # which defeats hackers trying to crack millions of passwords quickly.
    argon2__time_cost=3,  # Iterations (increase for security, decrease for speed)
    argon2__memory_cost=65536, # Memory usage
    argon2__parallelism=4 # CPU threads used
)

def hash_password(password: str) -> str:
    """Hashes a plaintext password using Argon2id and a unique, random salt."""
    # Argon2 automatically generates a unique SALT and stores it with the hash.
    # The SALT prevents hackers from using pre-calculated tables (rainbow tables).
    print("--- HASHING IN PROGRESS ---")
    password_hash = pwd_context.hash(password)
    print(f"Plaintext Password: {password}")
    print(f"Generated Hash: {password_hash}")
    return password_hash

def verify_password(password: str, hashed_password: str) -> bool:
    """Verifies a plaintext password against the stored hash."""
    print("\n--- VERIFICATION ATTEMPT ---")
    # The verify function automatically extracts the salt and parameters from the hash
    # and re-calculates the hash to see if it matches.
    is_valid = pwd_context.verify(password, hashed_password)
    print(f"Verification Status: {'SUCCESS' if is_valid else 'FAILED'}")
    return is_valid

# --- DEMONSTRATION ---

# 1. Store the password (Simulate User Registration)
secret_password = "MyStrongSecureP@ssword!1"
stored_hash = hash_password(secret_password)

# 2. Verification Attempt 1: Successful Login
print("\n[Attempt 1: Correct Password]")
verify_password(secret_password, stored_hash)

# 3. Verification Attempt 2: Incorrect Password
print("\n[Attempt 2: Incorrect Password Guess]")
verify_password("WrongGuess123", stored_hash)

# 4. Verification Attempt 3: Even if the input is the same, the hash changes (due to the salt)
#    This shows that Argon2 protects against "rainbow table" attacks.
print("\n[Attempt 3: Hashing the same password again generates a DIFFERENT hash]")
hash_password(secret_password)
# The output hash in Attempt 3 will be different from the one generated in step 1,
# even though the input password is the same! This is the power of salting.
