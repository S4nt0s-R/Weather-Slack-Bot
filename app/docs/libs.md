# Libraries Documentation

## slack-bolt
**Purpose:** Python framework for building Slack apps with ease.

**Installation:** `pip install slack-bolt`

**Key Features:**
- **App Class**: Main entry point for creating a Slack bot application
- **Decorators**: `@app.message()`, `@app.command()`, `@app.error` for handling events and commands
- **Built-in Error Handling**: Global error handler for exception management

**Usage in this project:**
- Initializes the Slack app with bot token and signing secret
- Handles the `/jumo_weather` slash command
- Sends formatted weather messages back to Slack users
- Includes logging integration for debugging

**Example:**
```python
from slack_bolt import App

app = App(token=SLACK_BOT_TOKEN, signing_secret=SLACK_SIGNING_SECRET)

@app.command("/jumo_weather")
def weather_command_handler(ack, command, respond):
    ack()
    # Process command and respond with weather data
    respond(weather_message)

app.start(port=3000)
```

**References:**
- https://github.com/slackapi/bolt-python
- https://docs.slack.dev/tools/bolt-python/

---

## ngrok
**Purpose:** Exposes your local server to the internet via secure tunnels.

**Installation:** `brew install ngrok` or download from https://ngrok.com/

**Key Features:**
- **HTTP/HTTPS Tunneling**: Forwards traffic from a public URL to your local machine
- **Free Tier**: Sufficient for development and testing
- **Dynamic URLs**: Each session gets a new public URL (or use custom domains with paid plans)

**Usage in this project:**
- Exposes the local Flask/Slack app running on port 3000 to the internet
- Provides a public URL for Slack's Event Subscriptions and Slash Commands webhooks
- Slack uses this URL to send requests to your bot

**How to use:**
```bash
ngrok http 3000
```
This command outputs a public URL like: `https://abc123.ngrok.io`

**Configuration in Slack:**
1. Copy the ngrok URL from the terminal
2. Go to your Slack app settings → Event Subscriptions → Request URL
3. Enter: `https://abc123.ngrok.io/slack/events`
4. Slack will verify the URL and enable event subscriptions

**Important Notes:**
- The ngrok URL changes each time you restart unless you have a paid account
- Update the Slack app settings with the new URL after each ngrok restart
- Useful for local development but not suitable for production (use a cloud server instead)

**References:**
- https://ngrok.com/docs
- https://ngrok.com/docs/getting-started

---

## gpg
**Purpose:** GNU Privacy Guard encrypts and signs data cryptographically.

**Installation:**
```bash
brew install gnupg
```

**Key Features:**
- **Key Generation**: Create PGP keys for encryption/decryption
- **Batch Mode**: Automate key generation without interactive prompts
- **Fingerprints**: Each key has a unique fingerprint for identification
- **No Protection**: Option to create unprotected keys for automation

**Setup in this project:**
Generate a GPG key for use with SOPS encryption:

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

This command generates a 4096-bit RSA key with no expiration date. The key fingerprint will be used in the SOPS configuration.

**References:**
- https://gnupg.org/
- https://linux.die.net/man/1/gpg

---

## sops
**Purpose:** Secrets Operations (SOPS) encrypts/decrypts secret files using PGP, AWS KMS, or other key management systems.

**Installation:**
```bash
brew install sops
```

**Key Features:**
- **Multiple Key Support**: Works with GPG, AWS KMS, GCP KMS, Azure Key Vault, and Vault
- **YAML/JSON Support**: Encrypts specific fields in structured files
- **In-place Encryption**: Modify files while keeping format intact
- **Transparent**: Easy to integrate into CI/CD pipelines

**Configuration:**
Create a `.sops.yaml` file in your home directory to specify which keys to use:

```yaml
creation_rules:
    - pgp: >-
        A2B73FB4DA0891B38EECD35B47991CD146C9C4BC
```

**Remember to replace the key fingerprint with the one generated from your GPG key.**

**Usage in this project:**
Encrypt the `app/secrets.yaml` file:
```bash
sops -e --in-place app/secrets.yaml
```

Decrypt the file for viewing/editing:
```bash
sops -d --in-place app/secrets.yaml
```

SOPS integrates with the vault service to securely manage sensitive configuration data like API tokens and credentials.

**References:**
- https://github.com/mozilla/sops
- https://mozilla-sops.readthedocs.io/

