-- One row per shared reading. Only these four values are stored: no IP, no id, no user agent.
CREATE TABLE IF NOT EXISTS readings (
  received_hour INTEGER NOT NULL,  -- server time, rounded down to the hour (unix seconds)
  pct REAL NOT NULL,               -- rate_limits.seven_day.used_percentage
  resets_at INTEGER NOT NULL,      -- rate_limits.seven_day.resets_at
  plan TEXT NOT NULL               -- pro | max5 | max20 | ultra | unknown (as the user chose)
);
CREATE INDEX IF NOT EXISTS idx_reset ON readings(resets_at);
