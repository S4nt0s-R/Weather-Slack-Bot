## Slack Bot Setup
This bot uses the OpenWeatherMap API to fetch weather and forecast data for a given city and responds via Slack commands.

### Create Slack app
https://docs.slack.dev/app-manifests/configuring-apps-with-app-manifests

### OAuth & Permissions
**Bot Token Scopes:**
- `chat:write` - Allow bot to send messages
- `commands` - Handle slash commands

### Slash Commands
Configure the `/jumo_weather` slash command:
1. Go to Slash Commands in your Slack app settings
2. Create a new command `/jumo_weather`
3. Set the Request URL to your ngrok endpoint: `https://<ngrok-url>/slack/events`
4. Short Description: "Get weather for a city"
5. Usage hint: `[city]`

### Implementation Details
The bot responds to the `/jumo_weather` command with:
- **Current Weather**: Temperature and "feels like" temperature for the specified city
- **5-Day Forecast**: Temperature and "feels like" temperature for each day

### Example Usage
```
/jumo_weather Lisbon
```

**Response:**
```
Current Weather in Lisbon
Temperature: 22.24°C (feels like 22.3°C)
5-Day Forecast for Lisbon
2026-06-07 21:00:00: 17.61°C (feels like 17.36°C)
2026-06-08 21:00:00: 17.8°C (feels like 17.75°C)
...
```

### Bot Permissions
- **Install to workspace**: Required for the bot to access your Slack workspace
- **Add Bot to channel**: Use `/invite @Bot` to add the bot to specific channels

### Request URL Setup
Use ngrok to expose your local server:
```bash
ngrok http 3000
```
Then configure this URL in your Slack app settings.

### References
- https://github.com/slackapi/bolt-python
- https://docs.slack.dev/tools/bolt-python/reference/app/app.html
- https://slack.dev/python-slack-sdk/