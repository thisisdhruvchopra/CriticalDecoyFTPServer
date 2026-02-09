import logging
import os
from datetime import datetime

try:
    from pyftpdlib.authorizers import DummyAuthorizer
    from pyftpdlib.handlers import FTPHandler
    from pyftpdlib.servers import FTPServer
except ImportError as exc:
    raise SystemExit("pyftpdlib is required. Install with: pip install -r requirements.txt") from exc

BASE_DIR = os.path.dirname(__file__)
FTP_ROOT = os.environ.get("FTP_ROOT", os.path.join(BASE_DIR, "ftp_root"))
LOG_DIR = os.environ.get("FTP_LOG_DIR", os.path.join(BASE_DIR, "logs"))
LOG_FILE = os.path.join(LOG_DIR, "ftp_access.log")

FTP_USER = os.environ.get("FTP_USER", "ns_research_admin")
FTP_PASS = os.environ.get("FTP_PASS", "NorthStar!FTP2024")
PORT = int(os.environ.get("FTP_PORT", "21"))
BIND_ADDR = os.environ.get("FTP_BIND", "0.0.0.0")

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(FTP_ROOT, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def log_event(message):
    logging.info(message)


class TelemetryHandler(FTPHandler):
    def on_connect(self):
        log_event(f"CONNECT | {self.remote_ip}:{self.remote_port}")

    def on_disconnect(self):
        log_event(f"DISCONNECT | {self.remote_ip}:{self.remote_port}")

    def on_login(self, username):
        log_event(f"LOGIN_OK | user={username} | ip={self.remote_ip}")

    def on_login_failed(self, username, password):
        log_event(f"LOGIN_FAIL | user={username} | ip={self.remote_ip}")

    def on_file_sent(self, file):
        log_event(f"DOWNLOAD | file={file} | user={self.username} | ip={self.remote_ip}")

    def on_file_received(self, file):
        log_event(f"UPLOAD | file={file} | user={self.username} | ip={self.remote_ip}")


if __name__ == "__main__":
    authorizer = DummyAuthorizer()
    authorizer.add_user(FTP_USER, FTP_PASS, FTP_ROOT, perm="elradfmwMT")

    handler = TelemetryHandler
    handler.authorizer = authorizer
    handler.banner = "NSRI FTP Server (vsftpd 2.3.4)"

    server = FTPServer((BIND_ADDR, PORT), handler)

    log_event(
        "START | {timestamp} | bind={bind}:{port} | root={root} | user={user}".format(
            timestamp=datetime.utcnow().isoformat() + "Z",
            bind=BIND_ADDR,
            port=PORT,
            root=FTP_ROOT,
            user=FTP_USER,
        )
    )

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log_event("STOP | keyboard interrupt")
