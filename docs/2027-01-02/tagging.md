# Tagging behavior

Tags are normalized by trimming leading/trailing whitespace, collapsing internal whitespace, and case-folding. Empty tags are discarded. Duplicate tags are removed while preserving the first occurrence order.

This keeps filtering predictable without silently changing the order chosen by the note author.