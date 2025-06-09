from taskflow.storage import add_task, list_tasks, mark_done


def test_add_and_list(tmp_path, monkeypatch):
    from taskflow import storage
    monkeypatch.setattr(storage, "DEFAULT_HOME", tmp_path)
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "tasks.jsonl")

    t = add_task("hello", ["x"]) 
    tasks = list_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "hello"


def test_mark_done(tmp_path, monkeypatch):
    from taskflow import storage
    monkeypatch.setattr(storage, "DEFAULT_HOME", tmp_path)
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "tasks.jsonl")

    t = add_task("x")
    assert not list_tasks()[0].is_done()
    mark_done(t.id)
    assert list_tasks()[0].is_done()

