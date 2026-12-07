from jobfeed.feed import search, load
from app import get_jobs

def test_search_filters_and_sorts():
    jobs = load()
    result = search(jobs, city='pUnE', role_contains='ANALYST')
    assert result
    assert all(j['city'] == 'Pune' and 'analyst' in j['title'].lower() for j in result)
    assert [j['posted_on'] for j in result] == sorted((j['posted_on'] for j in result), reverse=True)
    from jobfeed.feed import is_fresher
    assert all(is_fresher(j) for j in result)

def test_optional_fresher_filter():
    jobs = load()
    assert len(search(jobs, fresher_only=False)) >= len(search(jobs))
    assert search(jobs, city='Unknown') == []

def test_endpoint():
    assert get_jobs('Pune', 'analyst') == search(load(), 'Pune', 'analyst')

def test_alias_and_newest_duplicate():
    old = dict(company='Acme', title='Analyst', city='Bangalore', experience='0-2 yrs', posted_on='2026-01-01')
    new = dict(old, city='Bengaluru', title='ANALYST', posted_on='2026-02-01')
    assert search([old, new], city='bangalore') == [new]
    assert old['city'] == 'Bangalore'
