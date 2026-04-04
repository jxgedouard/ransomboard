from app.services.fetcher import fetch_posts, fetch_groups
def test_fetch_posts_returns_list():
    assert type(fetch_posts()) == list
    assert len(fetch_posts()) > 0
    assert "post_title" in fetch_posts()[0]
    assert "group_name" in fetch_posts()[0]
    assert "discovered" in fetch_posts()[0]

def test_fetch_groups_returns_list():
    assert type(fetch_groups()) == list
    assert len(fetch_groups()) > 0
    assert "name" in fetch_groups()[0]

def test_post_has_required_fields():
    for post in fetch_posts()[:10]:
        assert "post_title" in post
        assert "group_name" in post
        assert "discovered" in post
    assert fetch_posts()[0]["post_title"] is not None