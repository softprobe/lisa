SELECT id, scope, target_service_name, target_agent_name, name, criteria, approved,
       created_at, updated_at
FROM lisa.policies
ORDER BY scope, target_service_name, target_agent_name, lower(name), id;
