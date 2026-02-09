# FTP Server (Decoy)

This is a decoy FTP server for the ADAPT environment. It exposes realistic, non-sensitive documents to increase attacker dwell time and provide telemetry.

## Files and credentials

Default credentials (override via env):
- User: `ns_research_admin`
- Pass: `NorthStar!FTP2024`

FTP root: `ftp_root/`
Logs: `logs/ftp_access.log`

## Run

```bash
cd /path/to/ADAPT/FTPServer
bash ./start_ftp.sh
```

To change bind or port:

```bash
export FTP_BIND=0.0.0.0
export FTP_PORT=21
bash ./start_ftp.sh
```

## Notes

- Ensure security groups allow TCP 21 from the intended networks.
- Files under `ftp_root/restricted/` are decoys only.
