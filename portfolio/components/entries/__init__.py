"""Résumé-style entries, each rendering one data model."""

from portfolio.components.entries.education_entry import education_entry
from portfolio.components.entries.experience_timeline import experience_timeline_items
from portfolio.components.entries.job_entry import job_entry
from portfolio.components.entries.project_entry import project_entry

__all__ = ["education_entry", "experience_timeline_items", "job_entry", "project_entry"]
