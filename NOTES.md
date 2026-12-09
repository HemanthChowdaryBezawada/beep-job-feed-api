# Implementation Notes

- Fixed city alias normalization to handle case-insensitive inputs.
- Fixed experience parsing to use the lowest number in a range.
- Fixed duplicate detection to ignore case in company, title, and city.
- Added fresher-only job search with optional city and role filters.
- Added newest-first sorting using the `posted_on` field.
- Added a FastAPI `GET /jobs` endpoint with `city` and `q` query parameters.
- Added automated API tests for all jobs, city filtering, role filtering, and combined filters.
- Reused the existing feed and search logic instead of duplicating filtering in the API.
- Did not add a frontend or deployment because this submission follows the backend track.