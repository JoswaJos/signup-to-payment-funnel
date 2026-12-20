BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "events" (
	"event_id"	TEXT,
	"user_id"	TEXT NOT NULL,
	"event_name"	TEXT NOT NULL CHECK("event_name" IN ('signup', 'kyc_complete', 'plan_selected', 'payment_attempt', 'payment_success')),
	"event_timestamp"	TEXT NOT NULL,
	"payment_method"	TEXT,
	"status"	TEXT,
	PRIMARY KEY("event_id"),
	FOREIGN KEY("user_id") REFERENCES "users"("user_id")
);
CREATE TABLE IF NOT EXISTS "users" (
	"user_id"	TEXT,
	"signup_date"	TEXT NOT NULL,
	"device_type"	TEXT NOT NULL CHECK("device_type" IN ('android', 'ios', 'web')),
	"channel"	TEXT NOT NULL CHECK("channel" IN ('organic', 'paid_social', 'referral', 'search')),
	PRIMARY KEY("user_id")
);
CREATE INDEX IF NOT EXISTS "idx_events_user_stage" ON "events" (
	"user_id",
	"event_name",
	"event_timestamp"
);
COMMIT;
