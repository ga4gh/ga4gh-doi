# 1. DB architecture decisions

Date: 2026-10-30

## Status

Accepted

## Context

Some db changes are needed from the original design to enable easy querying and track updated DOIs.

## Decision

Standards and posted content tables will now have is_current field to mark the version of the DOI that is most up to date.

## Consequences

The is_current field tracks which DOIs are to be displayed on the web page.
