# FRIDAY starter

Cloud-connected voice-assistant starter for Android/Termux.

## What this starter does
- Runs a FastAPI cloud brain with an OpenAI-compatible chat API.
- Stores conversation history locally on the server (SQLite).
- Provides a Termux client using `termux-speech-to-text` and `termux-tts-speak`.
- Implements turn-taking: FRIDAY does not speak while the user is recording; `stop` cancels speech.
- Keeps secrets on the server in environment variables.

## Important limits
This is a starter, not the finished always-on assistant. Termux voice commands are push-to-talk (run the client, then speak). Reliable always-on wake-word detection with the screen off needs a native Android foreground microphone service and is not provided by Termux alone. Android/Samsung protected areas such as Secure Folder still require the device's own authentication. Call answering and auto-response depend on Android/carrier permissions.

## Cloud setup
1. Deploy `server/` to a Python host that supports HTTPS and persistent storage.
2. Set environment variables:
   - `AI_BASE_URL` (OpenAI-compatible `/v1` base URL)
   - `AI_API_KEY`
   - `AI_MODEL`
   - `FRIDAY_TOKEN` (long random secret)
3. Start: `uvicorn app:app --host 0.0.0.0 --port 8000`
4. Put the HTTPS server URL and same token in the Termux client config.

## Termux setup
Install Termux and Termux:API from the same trusted source (for example, F-Droid), then in Termux:
```sh
pkg update -y
pkg install python termux-api -y
pip install requests
termux-setup-storage
```
Install the Termux:API Android companion app and grant microphone/audio permissions.
Edit `termux/friday_client.py` and set `SERVER_URL` and `FRIDAY_TOKEN`, then:
```sh
python friday_client.py
```
Say a command after the speech prompt. Say "stop" while FRIDAY is speaking to cancel playback.

## APK path
The included Termux client is not an APK. To get the full APK with a screen-off wake word, add a native Kotlin Android app with a foreground microphone service, explicit microphone notification, and on-device wake-word engine. Do not try to keep a hidden microphone running. Build/sign that Android project with Gradle (locally or in a cloud CI such as GitHub Actions). This starter deliberately does not claim to generate an APK.
