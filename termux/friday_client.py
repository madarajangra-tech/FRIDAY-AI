import subprocess, requests, sys, time

SERVER_URL = "https://YOUR-CLOUD-HOST.example"
FRIDAY_TOKEN = "PUT_THE_SAME_LONG_RANDOM_TOKEN_HERE"
USER_ID = "owner"
HEADERS = {"X-Friday-Token": FRIDAY_TOKEN}

def say(text):
    # Termux:API TTS. This process is interruptible by the stop command below.
    return subprocess.Popen(["termux-tts-speak", "-r", "1.0", text])

def listen():
    print("\nSpeak now...")
    result = subprocess.run(["termux-speech-to-text"], capture_output=True, text=True)
    spoken = (result.stdout or "").strip()
    return spoken

def ask_friday(text):
    r = requests.post(SERVER_URL.rstrip("/") + "/chat",
        headers=HEADERS, json={"user_id": USER_ID, "text": text}, timeout=75)
    r.raise_for_status()
    return r.json()["reply"]

def main():
    print("FRIDAY Termux voice client. Ctrl+C to exit.")
    while True:
        try:
            text = listen()
            if not text:
                continue
            if text.lower().strip() in {"exit", "quit", "goodbye"}:
                print("Goodbye.")
                break
            reply = ask_friday(text)
            print("FRIDAY:", reply)
            proc = say(reply)
            # A second speech capture while TTS is playing can act as an interruption.
            # Device audio routing varies; use the keyboard 's' fallback if needed.
            print("Press 's' then Enter to stop speech, or wait for FRIDAY to finish.")
            while proc.poll() is None:
                try:
                    import select
                    ready, _, _ = select.select([sys.stdin], [], [], 0.25)
                    if ready and sys.stdin.readline().strip().lower() == "s":
                        proc.terminate()
                        break
                except (OSError, ValueError):
                    time.sleep(0.25)
        except KeyboardInterrupt:
            print("\nStopping FRIDAY.")
            break
        except Exception as e:
            print("FRIDAY connection error:", e)
            time.sleep(2)

if __name__ == "__main__":
    main()
