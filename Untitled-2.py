import requests

BASE = 'https://jsonplaceholder.typicode.com'

def test_list_posts():
    resp = requests.get(f'{BASE}/posts')
    assert resp.status_code == 200
    assert len(resp.json()) == 100, "应该返回 100 条"
    print("✓ 列表接口通过")

def test_get_user():
    resp = requests.get(f'{BASE}/users/1')
    assert resp.status_code == 200
    assert 'name' in resp.json()
    print("✓ 用户接口通过")

test_list_posts()
test_get_user()