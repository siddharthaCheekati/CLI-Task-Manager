import pytest
import task_manager as tm
@pytest.fixture(autouse=True)
def temporary_storage(tmp_path, monkeypatch):
    monkeypatch.setattr(
        tm, "FILE_NAME", tmp_path / "tasks.json"
    )

def test_add_task():
    task = tm.add_task("Study Python", "2026-12-20")

    assert task["title"] == "Study Python"
    assert task["status"] == "pending"
    assert len(tm.load_tasks()) == 1

def test_filter_by_status():
    task = tm.add_task("Study Python", "2026-12-20")
    tm.add_task("Complete Assignment", "2026-12-21")

    tm.complete_task(task["id"])

    result = tm.filter_tasks(
        tm.load_tasks(), status="completed"
    )

    assert len(result) == 1
    assert result[0]["title"] == "Study Python"

def test_filter_by_due_date():
    tm.add_task("Task One", "2026-12-20")
    tm.add_task("Task Two", "2026-12-21")

    result = tm.filter_tasks(
        tm.load_tasks(), due_date="2026-12-20"
    )

    assert len(result) == 1
    assert result[0]["title"] == "Task One"

def test_complete_task():
    task = tm.add_task("Finish Project", "2026-12-20")

    assert tm.complete_task(task["id"]) is True
    assert tm.load_tasks()[0]["status"] == "completed"

def test_delete_task():
    task = tm.add_task("Temporary Task", "2026-12-20")

    assert tm.delete_task(task["id"]) is True
    assert tm.load_tasks() == []

def test_invalid_date():
    with pytest.raises(ValueError):
        tm.add_task("Invalid Task", "2026-15-40")