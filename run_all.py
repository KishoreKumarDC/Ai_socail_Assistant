# import subprocess
# import sys
# import os

#  # Get current directory
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# def run_backend():
#      return subprocess.Popen(
#          ["uvicorn", "backend.app:app", "--reload"],
#          cwd=BASE_DIR
#      )


# def run_telegram():
#      return subprocess.Popen(
#          [sys.executable, "telegram_bot.py"],
#          cwd=BASE_DIR
#      )

# if __name__ == "__main__":
#      print("🚀 Starting Backend...")
#      backend = run_backend()

#      print("🤖 Starting Telegram Bot...")
#      telegram = run_telegram()

#      print("🖥 Starting Desktop AI...")
    

#      backend.wait()
#      telegram.wait()


import subprocess
import sys
import os
import time

# Get project root directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def run_backend():
    print("🚀 Starting FastAPI Backend...")
    return subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "backend.app:app",
            "--host",
            "0.0.0.0",
            "--port",
            "8000"
        ],
        cwd=BASE_DIR
    )

def run_telegram():
    print("🤖 Starting Telegram Bot...")
    return subprocess.Popen(
        [sys.executable, "telegram_bot.py"],
        cwd=BASE_DIR
    )

if __name__ == "__main__":
    try:
        backend = run_backend()

        # Small delay to allow backend startup
        time.sleep(3)

        telegram = run_telegram()

        print("✅ All services started successfully!")
        print("🌐 Backend running on: http://localhost:8000")

        backend.wait()
        telegram.wait()

    except KeyboardInterrupt:
        print("\n🛑 Shutting down services...")
        backend.terminate()
        telegram.terminate()
    