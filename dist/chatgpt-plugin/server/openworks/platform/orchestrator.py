"""Agent orchestrator: runs each workflow on a schedule or when an event fires."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable

@dataclass
class Job:
    name: str
    fn: Callable
    every: str = "daily"          # daily | weekly | event
    event: str | None = None      # e.g. "invoice.created"
    last_run: datetime | None = None

@dataclass
class Orchestrator:
    jobs: list[Job] = field(default_factory=list)

    def schedule(self, name, fn, every="daily", event=None):
        self.jobs.append(Job(name, fn, every, event))

    def due(self, now: datetime):
        out = []
        for j in self.jobs:
            if j.every == "event":
                continue
            gap = 1 if j.every == "daily" else 7
            if j.last_run is None or (now - j.last_run).days >= gap:
                out.append(j)
        return out

    def tick(self, now: datetime | None = None, **ctx):
        now = now or datetime.now()
        for j in self.due(now):
            j.fn(**ctx)
            j.last_run = now

    def emit(self, event: str, **ctx):
        for j in self.jobs:
            if j.every == "event" and j.event == event:
                j.fn(**ctx)
