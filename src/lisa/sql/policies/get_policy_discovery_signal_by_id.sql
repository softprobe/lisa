SELECT id, session_id, activity_id, service_name, agent_name, summary, span_ids, evidence, created_at
FROM lisa.policy_discovery_signals
WHERE id = %(id)s;
