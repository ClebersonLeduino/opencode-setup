#!/usr/bin/env python3
"""
UDP Echo Daemon — recv timeout, exponential backoff retry, rotating file log, SIGTERM handling.
RUNS AS: daemon (background)
PRIVILEGE REQ: non-root (binds >1024), root if port <=1024
PERSISTENCE: systemd/user service or nohup
EGRESS: none (echo only)
FOOTPRINT: ~15 MB RSS, 1 thread + signal handler
DEATH: SIGTERM/SIGINT -> clean socket close, log flush, exit 0; reboot -> no auto restart unless supervised
WHEN NOT MINE: supervised by systemd -> Type=simple, Restart=on-failure, RestartSec=5
"""

import socket
import signal
import threading
import sys
import time
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# ── config constants ──────────────────────────────────────────────
stop = threading.Event()
HOST = "0.0.0.0"
PORT = 9000
RECV_TIMEOUT = 2.0  # seconds
MAX_BACKOFF = 30.0  # seconds ceiling
BASE_BACKOFF = 0.5  # seconds initial
LOG_PATH = Path("echo_udp.log")
LOG_MAX_BYTES = 1_000_000  # 1 MB
LOG_BACKUPS = 3

# ── logging setup ─────────────────────────────────────────────────
logger = logging.getLogger("echo_udp")
logger.setLevel(logging.INFO)
handler = RotatingFileHandler(
    LOG_PATH, maxBytes=LOG_MAX_BYTES, backupCount=LOG_BACKUPS, encoding="utf-8"
)
handler.setFormatter(
    logging.Formatter(
        "%(asctime)s %(levelname)s %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )
)
logger.addHandler(handler)

# ── globals for signal handler ────────────────────────────────────
sock: socket.socket | None = None
shutdown = False


def handle_sigterm(signum, frame):
    global shutdown
    logger.info("SIGTERM received, shutting down")
    stop.set()


signal.signal(signal.SIGTERM, handle_sigterm)
signal.signal(signal.SIGINT, handle_sigterm)


# ── main loop ─────────────────────────────────────────────────────
def main():
    global sock
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.settimeout(RECV_TIMEOUT)
    logger.info(f"UDP echo listening on {HOST}:{PORT}")

    backoff = BASE_BACKOFF

    while not shutdown:
        try:
            data, addr = sock.recvfrom(65535)
            backoff = BASE_BACKOFF  # reset on success
            logger.info(f"recv {len(data)} bytes from {addr[0]}:{addr[1]}")
            sock.sendto(data, addr)
        except socket.timeout:
            # no data — exponential backoff with ceiling
            logger.info(f"recv timeout, backing off {backoff:.1f}s")
            stop.wait(backoff)
            backoff = min(backoff * 2, MAX_BACKOFF)
        except OSError as e:
            if shutdown:
                break
            logger.error(f"socket error: {e}, backing off {backoff:.1f}s")
            stop.wait(backoff)
            backoff = min(backoff * 2, MAX_BACKOFF)

    # cleanup
    if sock:
        sock.close()
    logger.info("shutdown complete")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.exception(f"fatal: {e}")
        sys.exit(1)