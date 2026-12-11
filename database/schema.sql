CREATE TABLE IF NOT EXISTS intersections (
 intersection_id SERIAL PRIMARY KEY, name TEXT NOT NULL,
 latitude DOUBLE PRECISION, longitude DOUBLE PRECISION, status TEXT NOT NULL DEFAULT 'DEMO'
);
CREATE TABLE IF NOT EXISTS cameras (
 camera_id SERIAL PRIMARY KEY, intersection_id INTEGER REFERENCES intersections(intersection_id),
 direction TEXT NOT NULL CHECK(direction IN ('NORTH','SOUTH','EAST','WEST')),
 source_uri TEXT, status TEXT NOT NULL DEFAULT 'DEMO'
);
CREATE TABLE IF NOT EXISTS vehicles (
 track_id BIGINT PRIMARY KEY, camera_id INTEGER REFERENCES cameras(camera_id),
 vehicle_class TEXT NOT NULL, first_seen TIMESTAMPTZ NOT NULL, last_seen TIMESTAMPTZ NOT NULL,
 direction TEXT, avg_speed DOUBLE PRECISION
);
CREATE TABLE IF NOT EXISTS traffic_records (
 record_id BIGSERIAL PRIMARY KEY, camera_id INTEGER REFERENCES cameras(camera_id),
 recorded_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), count_by_class JSONB NOT NULL DEFAULT '{}'::jsonb,
 pcu DOUBLE PRECISION NOT NULL DEFAULT 0, density DOUBLE PRECISION NOT NULL DEFAULT 0,
 queue_m DOUBLE PRECISION, avg_wait_s DOUBLE PRECISION
);
CREATE TABLE IF NOT EXISTS signal_history (
 sig_id BIGSERIAL PRIMARY KEY, intersection_id INTEGER REFERENCES intersections(intersection_id),
 phase TEXT, green_s INTEGER, mode TEXT CHECK(mode IN ('AI','MANUAL','FALLBACK','FIXED')),
 reason TEXT, recorded_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS alerts (
 alert_id BIGSERIAL PRIMARY KEY, camera_id INTEGER REFERENCES cameras(camera_id),
 alert_type TEXT NOT NULL, severity TEXT NOT NULL, message TEXT,
 recorded_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), acknowledged_by INTEGER
);
CREATE TABLE IF NOT EXISTS operators (
 operator_id SERIAL PRIMARY KEY, display_name TEXT NOT NULL, role TEXT NOT NULL, password_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS operator_logs (
 log_id BIGSERIAL PRIMARY KEY, operator_id INTEGER REFERENCES operators(operator_id),
 action TEXT NOT NULL, reason TEXT NOT NULL, recorded_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
-- Privacy: do not store faces or number plates in this academic demo.
