CREATE TABLE IF NOT EXISTS tenant (
    tenant_id   UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    code        VARCHAR(20) UNIQUE NOT NULL,
    name        VARCHAR(100) NOT NULL,
    state_code  VARCHAR(2) NOT NULL,
    config_json JSONB DEFAULT '{}',
    created_at  TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS gp (
    gp_code       VARCHAR(20) PRIMARY KEY,
    tenant_id     UUID NOT NULL REFERENCES tenant,
    name          VARCHAR(200) NOT NULL,
    block_code    VARCHAR(20),
    district_code VARCHAR(20),
    state_code    VARCHAR(2),
    pesa_flag     BOOLEAN DEFAULT FALSE,
    population    INTEGER,
    households    INTEGER
);

CREATE TABLE IF NOT EXISTS assessment (
    assessment_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id     UUID NOT NULL,
    gp_code       VARCHAR(20) NOT NULL,
    cycle_year    INT NOT NULL,
    subject_no    INT NOT NULL,
    status_score  NUMERIC(5,2),
    gcr           NUMERIC(5,2),
    attribution   NUMERIC(3,2),
    improvement   NUMERIC(5,2),
    performance   NUMERIC(5,2),
    tier          INT,
    class_band    VARCHAR(10),
    engine_version VARCHAR(10),
    UNIQUE (gp_code, cycle_year, subject_no)
);

CREATE TABLE IF NOT EXISTS gp_score (
    gp_code       VARCHAR(20),
    tenant_id     UUID NOT NULL,
    cycle_year    INT,
    status_composite      NUMERIC(5,2),
    improvement_composite NUMERIC(5,2),
    performance_composite NUMERIC(5,2),
    class_band    VARCHAR(10),
    quadrant      VARCHAR(10),
    floor_rule_ok BOOLEAN,
    PRIMARY KEY (gp_code, cycle_year)
);

CREATE TABLE IF NOT EXISTS scoring_rule (
    rule_id       UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id     UUID,
    rule_key      VARCHAR(50) NOT NULL,
    rule_ast      JSONB NOT NULL,
    engine_version VARCHAR(10) NOT NULL,
    effective_from DATE NOT NULL,
    effective_to   DATE
);

CREATE TABLE IF NOT EXISTS rule_trace (
    trace_id      UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    assessment_id UUID REFERENCES assessment,
    rule_key      VARCHAR(50),
    input_json    JSONB,
    output_json   JSONB,
    passed        BOOLEAN,
    failed_path   TEXT,
    failed_node   JSONB,
    resolved_vars JSONB,
    executed_at   TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS ml_signal (
    signal_id     UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id     UUID NOT NULL,
    gp_code       VARCHAR(20) NOT NULL,
    cycle_year    INT NOT NULL,
    signal_type   VARCHAR(30) NOT NULL,
    indicator_id  VARCHAR(10),
    value         NUMERIC,
    confidence    NUMERIC(3,2),
    explanation   JSONB,
    created_at    TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS policy_document (
    doc_id      UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id   UUID,
    title       TEXT NOT NULL,
    source      VARCHAR(100),
    subject_no  INT,
    scheme_code VARCHAR(30),
    content     TEXT NOT NULL,
    chunk_index INT DEFAULT 0,
    embedding   vector(1536),
    fts         tsvector GENERATED ALWAYS AS (to_tsvector('english', content)) STORED,
    metadata    JSONB DEFAULT '{}',
    created_at  TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_policy_embedding
    ON policy_document USING hnsw (embedding vector_cosine_ops);
CREATE INDEX IF NOT EXISTS idx_policy_fts
    ON policy_document USING GIN (fts);