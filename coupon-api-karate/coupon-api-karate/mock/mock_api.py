"""Mock coupon API backed by fictitious data.

Usage:
    python3 mock/mock_api.py
"""

import json
import logging
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

HOST = "0.0.0.0"
PORT = 8080

CART_TOTALS: dict[str, float] = {
    "CART-100": 100,
    "CART-4999": 49.99,
    "CART-50": 50,
}
EXPIRED_COUPON = "EXPIRED2026"
MIN_CART_AMOUNT = 50
DISCOUNT_DIVISOR = 10  # 10 % discount

logger = logging.getLogger(__name__)

ApiResponse = tuple[HTTPStatus, dict[str, Any]]


def error_response(status: HTTPStatus, error_code: str) -> ApiResponse:
    """Build the response for a rejected request."""
    return status, {"applied": False, "errorCode": error_code}


def apply_coupon(coupon_code: str, amount: float) -> ApiResponse:
    """Apply the coupon business rules to a cart amount."""
    if coupon_code == EXPIRED_COUPON:
        return error_response(HTTPStatus.BAD_REQUEST, "COUPON_EXPIRED")
    if amount < MIN_CART_AMOUNT:
        return error_response(HTTPStatus.BAD_REQUEST, "COUPON_MIN_NOT_MET")

    discount = amount / DISCOUNT_DIVISOR
    return HTTPStatus.OK, {
        "applied": True,
        "discount": discount,
        "finalAmount": amount - discount,
    }


class CouponRequestHandler(BaseHTTPRequestHandler):
    """Handle POST requests whose path is /<resource>/<coupon_code>/..."""

    def do_POST(self) -> None:
        """Validate the request and reply with the coupon result."""
        try:
            coupon_code = self.path.split("/")[2]
            cart_id = self._read_json_body()["cartId"]
            amount = CART_TOTALS.get(cart_id)
        except (IndexError, KeyError, TypeError, ValueError):
            self._send_json(
                *error_response(HTTPStatus.BAD_REQUEST, "INVALID_REQUEST")
            )
            return

        if amount is None:
            self._send_json(
                *error_response(HTTPStatus.NOT_FOUND, "CART_NOT_FOUND")
            )
            return

        self._send_json(*apply_coupon(coupon_code, amount))

    def _read_json_body(self) -> Any:
        """Read and decode the JSON request body."""
        length = int(self.headers["Content-Length"])
        if length < 0:
            raise ValueError("Content-Length must not be negative")
        return json.loads(self.rfile.read(length))

    def _send_json(self, status: HTTPStatus, payload: dict[str, Any]) -> None:
        """Serialize the payload and send it as a JSON response."""
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    """Start the mock server and serve until interrupted."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    with ThreadingHTTPServer((HOST, PORT), CouponRequestHandler) as server:
        logger.info("Mock running at http://localhost:%d", PORT)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            logger.info("Shutting down")


if __name__ == "__main__":
    main()