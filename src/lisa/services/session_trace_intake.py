"""Shared durable intake path for HTTP producers."""

from __future__ import annotations

from typing import Any

from ..repositories.session_evaluation_queue import SessionEvaluationQueue
from ..repositories.session_traces import SessionTraceStore


class SessionTraceQueueUnavailable(RuntimeError):
    pass


class SessionTraceIntake:
    def __init__(
        self,
        traces: SessionTraceStore,
        queue: SessionEvaluationQueue | None,
    ):
        self.traces = traces
        self.queue = queue

    def has_session(self, session_id: str) -> bool:
        return self.traces.has_manifest(session_id)

    def accept(self, bundle: dict[str, Any]) -> dict[str, Any]:
        if self.queue is None:
            raise SessionTraceQueueUnavailable("Lisa evaluation queue is not configured")
        stored = self.traces.persist(bundle)
        enqueued = self.queue.send(
            stored.session_id,
            stored.agent_name,
            stored.payload_hash,
            service_name=stored.service_name,
            service_names=list(stored.service_names),
            agent_names=list(stored.agent_names),
        )
        return {
            "session_id": stored.session_id,
            "service_name": stored.service_name,
            "service_names": list(stored.service_names),
            "agent_name": stored.agent_name,
            "agent_names": list(stored.agent_names),
            "status": "queued" if enqueued else "already_queued",
        }
