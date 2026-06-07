from app.tools.resume_parser import ResumeParser
from filesystem_mcp_server import FileSystemMCPServer


def test_batch_resume_parse():
    parser = ResumeParser()
    result = parser.parse("Skills: Python, SQL")
    assert "Skills: Python, SQL" in result["raw_text"]


def test_mcp_batch_process(tmp_path):
    (tmp_path / "resume1.txt").write_text("Skills: Python, Django")
    (tmp_path / "resume2.txt").write_text("Skills: JavaScript, React")
    (tmp_path / "resume3.txt").write_text("Skills: SQL, Excel")

    server = FileSystemMCPServer(str(tmp_path))
    result = server.batch_process(["resume1.txt", "resume2.txt", "resume3.txt"])

    assert result == [
        {"file": "resume1.txt", "status": "processed"},
        {"file": "resume2.txt", "status": "processed"},
        {"file": "resume3.txt", "status": "processed"},
    ]
