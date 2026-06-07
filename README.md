# Weather Bot

A Slack bot application that provides weather forecasts. Built with Python and Slack Bolt.

## Overview

This project integrates with Slack to deliver weather information via slash commands and message interactions. 
It uses SOPS for secure secrets management and ngrok for local development.

## Requirements

### System Dependencies
```bash
brew install gnupg        # For GPG key generation
brew install sops         # For secrets encryption/decryption
brew install ngrok        # For exposing local server to internet
```

### Python Dependencies
```bash
pip install -r requirements.txt
```

## Setup

### 1. Set up GPG Key for SOPS

Generate a GPG key for encryption:
```bash
export KEY_NAME="SOPS"
export KEY_COMMENT="test key for sops"

gpg --batch --full-generate-key <<EOF
%no-protection
Key-Type: 1
Key-Length: 4096
Subkey-Type: 1
Subkey-Length: 4096
Expire-Date: 0
Name-Comment: ${KEY_COMMENT}
Name-Real: ${KEY_NAME}
EOF
```

Copy the key fingerprint from the output.

### 2. Configure SOPS

Create `~/.sops.yaml` with your GPG key fingerprint:
```yaml
creation_rules:
    - pgp: >-
        YOUR_KEY_FINGERPRINT_HERE
```

### 3. Set Up Secrets

Place your Slack credentials in `app/secrets.yaml`:
```bash
sops app/secrets.yaml
```

## Folder Structure

```
weather_bot/
├── app/
│   ├── __init__.py           # Package initialization
│   ├── main.py               # Application entry point
│   ├── mapper.py             # Data models and schemas
│   ├── secrets.yaml          # Encrypted configuration (SOPS managed)
│   ├── services/
│   │   ├── bot.py            # Slack bot logic
│   │   └── open_weather.py   # API endpoints
│   ├── utils/
│   │   ├── logger.py         # Logging configuration
│   │   └── vault.py          # Secrets management
│   ├── docs/
│   │   ├── api.md            # API documentation
│   │   ├── bot.md            # Bot behavior documentation
│   │   └── libs.md           # Library reference guide
│   └── logs/
│       ├── app.log.*         # Application logs
├── requirements.txt          # Python dependencies
├── README.md                 # This file
```

## How to Run

### Local Development

1. Start ngrok to expose your local server:
   ```bash
   ngrok http 3000
   ```
   Copy the public URL (e.g., `https://abc123.ngrok.io`)

2. Update your Slack app settings with the ngrok URL:
   - Event Subscriptions Request URL: `https://abc123.ngrok.io/slack/events`
   - Slash Commands Request URL: `https://abc123.ngrok.io/slack/commands`

3. Run the application:
   ```bash
   python3 -m app.main.py
   ```

## Working with Secrets

### Encrypt secrets
```bash
sops -e --in-place app/secrets.yaml
```

### Decrypt secrets (for editing)
```bash
sops -d --in-place app/secrets.yaml
```

## References

- [Python Project Structure Guide](https://docs.python-guide.org/writing/structure/)
- [Slack Bolt Documentation](https://docs.slack.dev/tools/bolt-python/)
- [SOPS Documentation](https://mozilla-sops.readthedocs.io/)
- [ngrok Documentation](https://ngrok.com/docs) 