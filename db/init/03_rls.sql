ALTER TABLE gp ENABLE ROW LEVEL SECURITY;
ALTER TABLE assessment ENABLE ROW LEVEL SECURITY;
ALTER TABLE gp_score ENABLE ROW LEVEL SECURITY;
ALTER TABLE ml_signal ENABLE ROW LEVEL SECURITY;
ALTER TABLE scoring_rule ENABLE ROW LEVEL SECURITY;
ALTER TABLE policy_document ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS tenant_isolation ON gp;
CREATE POLICY tenant_isolation ON gp
  USING (tenant_id = current_setting('app.tenant_id', TRUE)::UUID);

DROP POLICY IF EXISTS tenant_isolation ON assessment;
CREATE POLICY tenant_isolation ON assessment
  USING (tenant_id = current_setting('app.tenant_id', TRUE)::UUID);

DROP POLICY IF EXISTS tenant_isolation ON gp_score;
CREATE POLICY tenant_isolation ON gp_score
  USING (tenant_id = current_setting('app.tenant_id', TRUE)::UUID);

DROP POLICY IF EXISTS tenant_isolation ON ml_signal;
CREATE POLICY tenant_isolation ON ml_signal
  USING (tenant_id = current_setting('app.tenant_id', TRUE)::UUID);

DROP POLICY IF EXISTS rule_read ON scoring_rule;
CREATE POLICY rule_read ON scoring_rule FOR SELECT
  USING (tenant_id IS NULL OR tenant_id = current_setting('app.tenant_id', TRUE)::UUID);

DROP POLICY IF EXISTS policy_read ON policy_document;
CREATE POLICY policy_read ON policy_document FOR SELECT
  USING (tenant_id IS NULL OR tenant_id = current_setting('app.tenant_id', TRUE)::UUID);