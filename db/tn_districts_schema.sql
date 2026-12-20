CREATE TABLE IF NOT EXISTS district (
    district_code    VARCHAR(20) PRIMARY KEY,
    district_name    VARCHAR(150) NOT NULL,
    short_name       VARCHAR(10),
    state_code       VARCHAR(2) NOT NULL,
    census2001_code  VARCHAR(10),
    census2011_code  VARCHAR(10),
    latitude         DOUBLE PRECISION,
    longitude        DOUBLE PRECISION
);

CREATE INDEX IF NOT EXISTS idx_district_state ON district(state_code);
