SELECT session_id, service_name, agent_name, activity_id
FROM lisa.policy_discovery_samples
WHERE session_id = %(session_id)s;
