from filesystem_mcp_server import FileSystemMCPServer
from pathlib import Path


def test_read_file(tmp_path):
    test_file = tmp_path / "sample.txt"
    test_file.write_text("hello")
    server = FileSystemMCPServer(str(tmp_path))

    assert server.read_file("sample.txt") == "hello"


def test_search_files(tmp_path):
    (tmp_path / "resume1.txt").write_text("Python, Django, SQL")
    (tmp_path / "resume2.txt").write_text("JavaScript, React")
    server = FileSystemMCPServer(str(tmp_path))

    results = server.search_files(".", "React")
    assert "resume2.txt" in results
    assert "resume1.txt" not in results


def test_batch_process(tmp_path):
    (tmp_path / "resume1.txt").write_text("Python")
    (tmp_path / "resume2.txt").write_text("JavaScript")
    server = FileSystemMCPServer(str(tmp_path))

    result = server.batch_process(["resume1.txt", "resume3.txt"])
    assert result == [
        {"file": "resume1.txt", "status": "processed"},
        {"file": "resume3.txt", "status": "not_found"},
    ]


def test_watch_directory(tmp_path):
    server = FileSystemMCPServer(str(tmp_path))
    watcher = server.watch_directory(".", poll_interval=0.1)

    # Initialize the watcher, then create a new file to trigger the event.
    next(watcher)
    (tmp_path / "resume1.txt").write_text("New resume")

    events = []
    for _ in range(5):
        event = next(watcher)
        events.append(event)
        if event.get("file") == "./resume1.txt":
            break

    assert any(event.get("event") == "resume_added" and event.get("file") == "./resume1.txt" for event in events)
