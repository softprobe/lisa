"""Human-readable projections of evaluation run context."""

from ..evaluation.prompt import format_trajectory_for_llm


def render_evaluation_context(inputs: dict) -> str:
    view = format_trajectory_for_llm(inputs.get("trajectory", {}).get("events", []))
    limitations = list((inputs.get("policy_selection") or {}).get("limitations", []))
    limitations.extend(view.limitations)
    disclosure = (
        "\nPrompt-view limitations (stored trajectory is unchanged):\n"
        + "\n".join(f"- {item}" for item in dict.fromkeys(limitations))
        + "\n"
        if limitations
        else ""
    )
    target_service = str(inputs.get("target_service_name") or "").strip()
    target_agent = str(inputs.get("target_agent_name") or "").strip()
    target_lines = ""
    if target_service:
        target_lines += f"Target service: {target_service}\n\n"
    if target_agent or not target_service:
        target_lines += f"Target agent: {target_agent or 'none'}\n\n"
    return (
        "# Evaluation run context\n\n"
        f"Policy: {inputs['policy_name']}\n\n"
        f"{target_lines}"
        f"Policy ID: {inputs['policy_id']}\n\n"
        f"Session: {inputs['session_id']}\n\n"
        f"Trace: {inputs['trace_id']}\n\n"
        "The compact trajectory is in inputs.json. "
        "The judge loads the current approved rule from lisa.policies "
        "using the stored policy name and ID.\n" + disclosure
    )
