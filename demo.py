import os
import secrets
import subprocess
import sys
import time
import urllib.parse
import urllib.request


# If your running this demo for the first time you must install flask. ---->  py -m pip install flask (Once only)
# Run by using in terminal : py demo.py 
# Feel free to test your own email and password by ----> py demo.py xxxxx@gmail.com  password
email = sys.argv[1] if len(sys.argv) > 1 else "itis3200@gmail.com"
password = sys.argv[2] if len(sys.argv) > 2 else "informationsecurity"

# This is a random key that is only an example that is used fore the instructions for the demo
key = secrets.token_hex(32)


for mode in ["broken", "secure"]:
    logfile = "app_" + mode + ".log"
    if os.path.exists(logfile):
        os.remove(logfile)


    settings = dict(os.environ, MODE=mode, LOG_HMAC_KEY=key)
    server = subprocess.Popen([sys.executable, "app.py"], env=settings)
    time.sleep(3)

    
    data = urllib.parse.urlencode({"email": email, "password": password}).encode()
    urllib.request.urlopen("http://localhost:5000/login", data=data)

    
    server.terminate()
    server.wait()

    # Display log
    print("\n" + mode.upper() + " MODE LOG")
    with open(logfile) as f:
        print(f.read())
