import hashlib
import hmac
import logging
import os
from flask import Flask, request


# There are two modes (broken and secure) which broken leaks everything, secure doesnt
mode = os.environ.get('MODE', "secure")

# This is the secret key used to scramble emails
secret_key=os.environ.get("LOG_HMAC_KEY", "")
if mode == "secure" and secret_key == "" :
    raise SystemExit('Set LOG_HMAC_KEY first (see the README)')


secret_names = ["password", "token",'secret'] #more can be added if needed


#Below is HMAC with secret key, ----> and same email in = same token out to match user
def scramble_email(email):
    
    digest = hmac.new(secret_key.encode(), email.lower().encode(), hashlib.sha256).hexdigest()
    return "user_"+digest[:8]

 # The below code will hide/mask IP adress by replacing last charecter with "x"
def hide_ip(ip):
    parts = ip.split(".")
    parts[-1]="x"
    return ".".join(parts)


def clean_log(record):
    # every single log message goes through here before its written (see below)
    message = record.getMessage()
    kept_words = []
    for word in message.split(" "):
        if "=" in word:
            name, value = word.split("=", 1)

            if name in secret_names:
                break 
            if name == "email":
                value = scramble_email(value)
            if name == 'ip':
                value = hide_ip(value)

            word = name+"="+value
        kept_words.append(word)
    record.msg = " ".join(kept_words)
    record.args = ()
    return True


logging.basicConfig(
    filename="app_" + mode + ".log",
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(message)s",
)


if mode == "secure":
    for handler in logging.getLogger().handlers:
        handler.addFilter(clean_log)
    logging.getLogger("werkzeug").setLevel(logging.WARNING)


app = Flask(__name__)
@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form['password']
    logging.info("Login attempt: email=%s ip=%s", email, request.remote_addr)
    logging.debug("DEBUG form: email=%s password=%s", email, password)  # ---> the mistake
    return "ok\n"



logging.info("Starting in %s mode", mode)
app.run(port=5000)