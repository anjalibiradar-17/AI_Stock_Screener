"""Angel One SmartAPI login and WebSocket market-data client."""
import os
import threading
import time

import pyotp
from dotenv import load_dotenv
from SmartApi import SmartConnect
from SmartApi.smartWebSocketV2 import SmartWebSocketV2

load_dotenv()


class AngelMarketData:
    def __init__(self):
        self.obj = None
        self.sws = None
        self.data = {}
        self.connected = False
        self.error = None
        self._lock = threading.Lock()
        self._thread = None
        self._subscribed = set()
        self._pending = []

    @staticmethod
    def _credentials():
        names = {
            "ANGEL_API_KEY": os.getenv("ANGEL_API_KEY"),
            "ANGEL_CLIENT_CODE": os.getenv("ANGEL_CLIENT_CODE"),
            "ANGEL_PIN": os.getenv("ANGEL_PIN"),
            "ANGEL_TOTP_SECRET": os.getenv("ANGEL_TOTP_SECRET"),
        }
        missing = [key for key, value in names.items() if not value]
        if missing:
            raise RuntimeError(
                "Angel One credentials are missing: " + ", ".join(missing)
                + ". Add them to your .env file (see .env.example)."
            )
        return names

    def login(self):
        if self.obj is not None and self.sws is not None:
            return

        credentials = self._credentials()
        self.obj = SmartConnect(api_key=credentials["ANGEL_API_KEY"])
        totp = pyotp.TOTP(credentials["ANGEL_TOTP_SECRET"]).now()
        session = self.obj.generateSession(
            credentials["ANGEL_CLIENT_CODE"],
            credentials["ANGEL_PIN"],
            totp,
        )
        if not session or not session.get("status"):
            self.obj = None
            raise RuntimeError(f"Angel One login failed: {session}")

        jwt = session["data"]["jwtToken"]
        feed_token = self.obj.getfeedToken()
        self.sws = SmartWebSocketV2(
            jwt,
            credentials["ANGEL_API_KEY"],
            credentials["ANGEL_CLIENT_CODE"],
            feed_token,
        )

    def _subscribe_pending(self):
        # SmartAPI supports batches; use one socket and send each batch on it.
        while self._pending:
            batch = self._pending[:1000]
            del self._pending[:1000]
            token_list = [{"exchangeType": 1, "tokens": batch}]
            self.sws.subscribe("NSE-SCREENER", 3, token_list)
            self._subscribed.update(batch)

    def subscribe(self, tokens):
        """Subscribe NSE tokens using a single WebSocket connection."""
        if self.sws is None:
            self.login()

        with self._lock:
            new_tokens = [
                str(token) for token in tokens
                if token and str(token) not in self._subscribed
                and str(token) not in self._pending
            ]
            self._pending.extend(new_tokens)

        def on_data(wsapp, message):
            token = str(message.get("token", ""))
            if token:
                with self._lock:
                    self.data[token] = message

        def on_open(wsapp):
            self.connected = True
            self.error = None
            try:
                with self._lock:
                    self._subscribe_pending()
            except Exception as exc:
                self.error = f"Subscription failed: {exc}"

        def on_error(wsapp, error):
            self.error = str(error)
            self.connected = False

        def on_close(wsapp):
            self.connected = False

        self.sws.on_data = on_data
        self.sws.on_open = on_open
        self.sws.on_error = on_error
        self.sws.on_close = on_close

        if self._thread is None or not self._thread.is_alive():
            self._thread = threading.Thread(
                target=self.sws.connect,
                daemon=True,
                name="AngelOneWebSocket",
            )
            self._thread.start()
        elif self.connected:
            try:
                with self._lock:
                    self._subscribe_pending()
            except Exception as exc:
                self.error = f"Subscription failed: {exc}"
                raise

    def get(self, token):
        with self._lock:
            return self.data.get(str(token))

    def close(self):
        if self.sws:
            try:
                self.sws.close_connection()
            except Exception:
                pass
        self.connected = False
