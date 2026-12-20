"""generate_data.py - mock data for the Sign-up to Payment Funnel.
Standard library only. Fixed seed, so every run gives the same data."""
import csv, random
from datetime import datetime, timedelta

random.seed(42)
N_USERS = 1000
START = datetime(2026, 12, 1)
FMT = "%Y-%m-%d %H:%M:%S"

DEVICES  = (["android"] * 5) + (["ios"] * 3) + (["web"] * 2)
CHANNELS = ["organic", "paid_social", "referral", "search"]
METHODS  = ["upi", "card", "netbanking", "wallet"]

# Chance a user moves on to the next stage
P_KYC, P_PLAN, P_ATTEMPT = 0.80, 0.78, 0.85
P_SUCCESS = {"upi": 0.75, "card": 0.80, "netbanking": 0.70, "wallet": 0.78}
ANDROID_UPI_SUCCESS = 0.45     # planted leak: UPI on Android fails a lot
P_PAID_SOCIAL_KYC = 0.60       # planted leak: paid social users drop at KYC

users, events = [], []
eid = 0

def add(uid, name, ts, method="", status=""):
    global eid
    eid += 1
    events.append([f"E{eid:06d}", uid, name, ts.strftime(FMT), method, status])
    if random.random() < 0.03:  # duplicate webhook: same data, new event_id
        eid += 1
        events.append([f"E{eid:06d}", uid, name, ts.strftime(FMT), method, status])

for i in range(1, N_USERS + 1):
    uid = f"U{i:04d}"
    device, channel = random.choice(DEVICES), random.choice(CHANNELS)
    t = START + timedelta(days=random.randint(0, 13), minutes=random.randint(0, 1439))
    users.append([uid, t.strftime(FMT), device, channel])
    add(uid, "signup", t)

    p_kyc = P_PAID_SOCIAL_KYC if channel == "paid_social" else P_KYC
    if random.random() > p_kyc:
        continue
    t += timedelta(hours=random.uniform(0.2, 24)); add(uid, "kyc_complete", t)

    if random.random() > P_PLAN:
        continue
    t += timedelta(hours=random.uniform(0.1, 12)); add(uid, "plan_selected", t)

    if random.random() > P_ATTEMPT:
        continue
    method = random.choices(METHODS, weights=[5, 3, 1, 1])[0]
    for attempt in range(3):           # up to 2 retries
        t += timedelta(minutes=random.uniform(1, 90))
        p = ANDROID_UPI_SUCCESS if (device == "android" and method == "upi") else P_SUCCESS[method]
        if random.random() < p:
            if random.random() < 0.04:  # late success, outside the 7-day window
                t += timedelta(days=8)
            add(uid, "payment_attempt", t, method, "success")
            add(uid, "payment_success", t, method, "success")
            break
        add(uid, "payment_attempt", t, method, random.choice(["failed", "failed", "pending"]))
        if random.random() < 0.5:      # half the users give up after a failure
            break
        if random.random() < 0.3:      # some switch method on retry
            method = random.choice(METHODS)

with open("users.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["user_id", "signup_date", "device_type", "channel"]); w.writerows(users)
with open("events.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["event_id", "user_id", "event_name", "event_timestamp", "payment_method", "status"])
    w.writerows(events)
print(f"users.csv: {len(users)} rows | events.csv: {len(events)} rows")