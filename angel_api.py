"""Optional standalone Angel One login check. The dashboard uses angel_market_data.py."""
import os

import pyotp
from dotenv import load_dotenv
from SmartApi import SmartConnect


def main():
    load_dotenv()
    required = ["ANGEL_API_KEY", "ANGEL_CLIENT_CODE", "ANGEL_PIN", "ANGEL_TOTP_SECRET"]
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise SystemExit(
            "Missing credentials in .env: " + ", ".join(missing)
        )

    client = SmartConnect(api_key=os.getenv("ANGEL_API_KEY"))
    otp = pyotp.TOTP(os.getenv("ANGEL_TOTP_SECRET")).now()
    response = client.generateSession(
        os.getenv("ANGEL_CLIENT_CODE"),
        os.getenv("ANGEL_PIN"),
        otp,
    )
    if response.get("status"):
        print("ANGEL ONE LOGIN: SUCCESS")
        print("Client code: configured")
        print("Feed token: generated")
    else:
        raise SystemExit(f"Angel One login failed: {response}")


if __name__ == "__main__":
    main()
