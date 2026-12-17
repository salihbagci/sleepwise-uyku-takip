# SleepWise — Local Sleep Tracking Dashboard

A Turkish-language Streamlit prototype for logging sleep times, viewing history and calculating rule-based suggestions. SQLite stores records locally. This is not a medical or machine-learning diagnostic application.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run uyku_app.py
python -m unittest test_auth -v
```

## Security
New accounts use PBKDF2-SHA256 with 600,000 iterations and unique salts. The default database is `sleepwise_local.db`, excluded from Git. The legacy tracked `sleepwise.db` is not used by default. Old plaintext credentials are rejected; existing users must register again in the new local database. Do not deploy publicly: rate limiting, account recovery, hardened session management and data protection still require work. If the historic database contains real user data, restrict access, reset affected credentials and arrange history cleanup. Never commit health records.

## Architecture
Streamlit → authentication → SQLite sleep records → duration calculations → charts and rule-based suggestions.

Author: Salih Bağcı.
