SELECT id, scope, target_service_name, target_agent_name, name, criteria, approved,
       created_at, updated_at
FROM (
    SELECT id, scope, target_service_name, target_agent_name, name, criteria, approved,
           created_at, updated_at,
           row_number() OVER (
               PARTITION BY name
               ORDER BY CASE
                            WHEN scope = 'agent' AND target_service_name <> '' THEN 0
                            WHEN scope = 'agent' THEN 1
                            WHEN scope = 'service' THEN 2
                            ELSE 3
                        END,
                        approved DESC, updated_at DESC, id DESC
           ) AS scope_priority
    FROM lisa.policies
    WHERE approved
      AND (
          scope = 'workspace'
          OR (
              scope = 'service'
              AND target_service_name = %(target_service_name)s
              AND %(target_service_name)s <> ''
          )
          OR (
              scope = 'agent'
              AND target_agent_name = %(target_agent_name)s
              AND %(target_agent_name)s <> ''
              AND (target_service_name = '' OR target_service_name = %(target_service_name)s)
          )
      )
) AS effective_policies
WHERE scope_priority = 1
ORDER BY lower(name), id;
