"""Collapsible résumé-style entries, each rendering one data model."""

from portfolio.components.entries.education_entry import education_entry
from portfolio.components.entries.job_entry import job_entry
from portfolio.components.entries.project_entry import project_entry

__all__ = ["education_entry", "job_entry", "project_entry"]
