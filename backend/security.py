import os

from pathlib import Path

from datetime import datetime, timedelta, timezone

import jwt

from pwdlib import PasswordHash

from dotenv import load_dotenv


# =====================================
# Environment Configuration
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


SECRET_KEY = os.getenv("SECRET_KEY")

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
)


if not SECRET_KEY or len(SECRET_KEY) < 32:

    raise ValueError(
        "A valid SECRET_KEY is required."
    )


# =====================================
# Password Hashing
# =====================================

password_hasher = PasswordHash.recommended()


def hash_password(password: str):

    return password_hasher.hash(password)


# =====================================
# Verify Password
# =====================================

def verify_password(
    password: str,
    hashed_password: str
):

    if not hashed_password:
        return False

    return password_hasher.verify(
        password,
        hashed_password
    )


# =====================================
# Create JWT Access Token
# =====================================

def create_access_token(user_id: int):

    current_time = datetime.now(timezone.utc)

    expire_time = current_time + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {

        "sub": str(user_id),

        "iat": current_time,

        "exp": expire_time
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# =====================================
# Decode and Verify JWT Token
# =====================================

def decode_access_token(token: str):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={
                "require": ["sub", "exp", "iat"]
            }
        )

        user_id = int(payload["sub"])

        if user_id <= 0:
            return None

        return user_id

    except (
        jwt.InvalidTokenError,
        ValueError,
        TypeError
    ):

        return None


# =====================================
# Security Test
# =====================================

if __name__ == "__main__":

    print("===================================")

    print("       DevInsight AI Lite")

    print("       Security Testing")

    print("===================================")

    test_password = "DemoPassword123!"

    hashed = hash_password(test_password)

    print("\nPassword hashed successfully.")

    print(
        "Correct Password:",
        verify_password(test_password, hashed)
    )

    print(
        "Wrong Password:",
        verify_password("WrongPassword", hashed)
    )

    token = create_access_token(1)

    print("\nJWT Token created successfully.")

    print(
        "Decoded User ID:",
        decode_access_token(token)
    )

    print(
        "Invalid Token:",
        decode_access_token("invalid-token")
    )

    print("\nSecurity Test Completed.")