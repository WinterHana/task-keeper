from sqlalchemy import event


def test_create_and_list(client):
    res = client.post("/tasks", json={"title": "테스트 할 일", "tags": ["개인", "긴급"]})
    assert res.status_code == 201
    body = res.json()
    assert body["title"] == "테스트 할 일"
    assert {t["name"] for t in body["tags"]} == {"개인", "긴급"}

    res = client.get("/tasks")
    assert res.status_code == 200
    tasks = res.json()
    assert len(tasks) == 1
    assert tasks[0]["tags"]


def test_list_tasks_query_count_is_constant(client, db_session):
    # 할 일 10개, 각각 고유 태그 + 공통 태그
    for i in range(10):
        client.post("/tasks", json={"title": f"할 일 {i}", "tags": [f"태그{i}", "공통"]})

    statements: list[str] = []

    def _record(conn, cursor, statement, *args):
        statements.append(statement)

    engine = db_session.get_bind()
    event.listen(engine, "before_cursor_execute", _record)
    try:
        res = client.get("/tasks")
    finally:
        event.remove(engine, "before_cursor_execute", _record)

    assert res.status_code == 200
    assert len(res.json()) == 10
    assert all(t["tags"] for t in res.json())
    # 할 일 1회 + 태그(selectinload) 1회. N+1이면 11회가 됩니다.
    assert len(statements) == 2, statements
