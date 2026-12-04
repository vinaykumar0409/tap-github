from unittest.mock import patch

import pytest
import requests

from tap_github.scraping import scrape_dependents


def page(url, body):
    response = requests.Response()
    response.status_code = 200
    response.url = url
    response._content = body.encode()
    return response


@pytest.mark.parametrize("menu", [False, True])
def test_follows_repository_and_relative_next_link(menu):
    start = "https://github.com/example/data/network/dependents"
    first_url = start + "?package_id=1" if menu else start
    menu_html = '<a class="select-menu-item" href="?package_id=1">package</a>' if menu else ""
    row = '<a data-hovercard-type="repository" href="/team/{name}"></a><svg class="octicon octicon-star"></svg>4<svg class="octicon octicon-repo-forked"></svg>2'
    next_link = '<div class="paginate-container"><a href="?cursor=abc">Next</a></div>'
    responses = [page(first_url, row.format(name="first") + next_link),
                 page(start + "?cursor=abc", row.format(name="second"))]
    with patch("requests.Session.get", side_effect=responses) as fetch, patch("time.sleep"):
        records = list(scrape_dependents(page(start, menu_html)))
    assert [call.args[0] for call in fetch.call_args_list] == [first_url, start + "?cursor=abc"]
    assert [record["name_with_owner"] for record in records] == ["team/first", "team/second"]
