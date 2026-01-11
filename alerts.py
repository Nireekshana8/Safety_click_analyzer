def alert_user(level, url):
    if level == "HIGH RISK":
        return f"⚠️ WARNING: {url} is highly risky!"
    elif level == "MEDIUM RISK":
        return f"⚠️ Caution: {url} may be suspicious."
    else:
        return f"✅ Safe: {url} seems fine."
