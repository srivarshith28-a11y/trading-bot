import hashlib
import hmac
import json
import logging
import os
import time
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class BinanceClientError(Exception):
    """Raised when Binance returns an error or the request cannot be completed."""


def load_env_file(path: str = ".env") -> None:
    if not os.path.exists(path):
        return

    with open(path, "r", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


class BinanceFuturesClient:
    def __init__(self) -> None:
        load_env_file()
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")
        self.logger = logging.getLogger(__name__)

        if not self.api_key or not self.api_secret:
            raise BinanceClientError(
                "Missing BINANCE_API_KEY or BINANCE_API_SECRET. Create a .env file first."
            )

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

    def signed_post(self, path: str, params: dict) -> dict:
        url = f"{self.base_url}{path}"
        request_params = {
            **params,
            "timestamp": int(time.time() * 1000),
            "recvWindow": 5000,
        }
        request_params["signature"] = self._sign(request_params)

        safe_params = {key: value for key, value in request_params.items() if key != "signature"}
        self.logger.info("POST %s params=%s", path, safe_params)

        full_url = f"{url}?{urlencode(request_params)}"
        request = Request(full_url, method="POST", headers={"X-MBX-APIKEY": self.api_key})

        try:
            with urlopen(request, timeout=15) as response:
                response_status = response.status
                response_body = response.read().decode("utf-8")
        except HTTPError as exc:
            response_status = exc.code
            response_body = exc.read().decode("utf-8")
        except URLError as exc:
            self.logger.exception("Network failure while calling Binance")
            raise BinanceClientError(f"Network error: {exc}") from exc

        try:
            response_data = json.loads(response_body)
        except json.JSONDecodeError as exc:
            self.logger.error("Non-JSON response: status=%s body=%s", response_status, response_body)
            raise BinanceClientError("Binance returned a non-JSON response") from exc

        self.logger.info("Response status=%s body=%s", response_status, response_data)

        if response_status >= 400:
            message = response_data.get("msg", "Unknown Binance API error")
            code = response_data.get("code", response_status)
            raise BinanceClientError(f"Binance API error {code}: {message}")

        return response_data
