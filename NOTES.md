# Implementation notes
- City alias lookup was case-sensitive; normalized whitespace and case before lookup.
- Experience parsing selected the last number; now uses the smallest number.
- Duplicate keys were case-sensitive; now normalize company, title and city.
- URL tracking parameters do not affect the existing company/title/city identity.
- Added case-insensitive search, optional fresher filtering and newest-first ordering.
- Search keeps the newest eligible duplicate; the original dedupe keeps the first.
- Discarded the old case-sensitive keys and last-number parsing; no data or original tests removed.
- Added FastAPI endpoint and separate regression tests; public deployment not yet verified.
