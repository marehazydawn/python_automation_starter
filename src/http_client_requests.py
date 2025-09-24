# src/http_client_request.py
from __future__ import annotations
import time
from typing import Any, Mapping, Optional
import requests

class HttpClient:
    def __init__(self, base_url: str, timeout: float = 10.0, retries: int = 3) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.retries = retries
        self._session = requests.Session()
        self._session.headers.update({"User-Agent": "starter/0.1"})

    def _request(self, method: str, path: str, **kwargs: Any) -> requests.Response:
        url = f"{self.base_url}/{path.lstrip('/')}"
        last_err: Optional[requests.RequestException] = None

        for attempt in range(1, self.retries + 1):
            try:
                resp = self._session.request(method=method, url=url, timeout=self.timeout, **kwargs)
                resp.raise_for_status()  # raises on 4xx/5xx
                return resp
            except requests.RequestException  as e:
                last_err = e
                # simple backoff: 0.5s, 1s, 2s...
                time.sleep(0.5 * (2 ** (attempt - 1)))
        assert last_err is not None
        raise last_err

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> Any:
        r = self._request("GET", path, params=params)
        return r.json()

    def post_json(self, path: str, data: dict[str, Any]) -> Any:
        r = self._request("POST", path, json=data)
        return r.json()

    def close(self) -> None:
        self._session.close()
