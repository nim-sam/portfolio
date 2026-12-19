"""Turns a mixed, newest-first list of jobs and education into timeline items."""

from portfolio.components.entries.education_entry import education_timeline_item
from portfolio.components.entries.job_entry import job_timeline_item
from portfolio.components.timeline import TimelineItem
from portfolio.data.models import Education, Job

# Vertical space after an entry, depending on the entry that follows it.
GAP_FULL = "36px"  # full entry -> full entry
GAP_GROUP_BREAK = "44px"  # between full entries and compact rows
GAP_COMPACT = "8px"  # compact row -> compact row


def _is_compact(entry: Job | Education) -> bool:
    return isinstance(entry, Job) and entry.compact


def _gap_between(current: Job | Education, nxt: Job | Education) -> str:
    if _is_compact(current) and _is_compact(nxt):
        return GAP_COMPACT
    if _is_compact(current) != _is_compact(nxt):
        return GAP_GROUP_BREAK
    return GAP_FULL


def _item(entry: Job | Education, gap_after: str) -> TimelineItem:
    if isinstance(entry, Education):
        return education_timeline_item(entry, gap_after)
    return job_timeline_item(entry, gap_after)


def experience_timeline_items(entries: list[Job | Education]) -> list[TimelineItem]:
    """One item per entry, in order. Spacing is roomy between full entries,
    a clear break where compact rows start, and tight between compact rows."""
    return [
        _item(entry, _gap_between(entry, entries[i + 1]) if i + 1 < len(entries) else "0")
        for i, entry in enumerate(entries)
    ]
