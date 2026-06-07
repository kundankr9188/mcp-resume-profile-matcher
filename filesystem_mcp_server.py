from mcp.server.fastmcp import FastMCP
import os
import time

mcp = FastMCP("filesystem-server")


@mcp.tool()
def read_file(path: str) -> str:
    """Read a file"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


@mcp.tool()
def list_directory(path: str) -> list:
    """List directory contents"""
    return os.listdir(path)


@mcp.tool()
def search_files(directory: str, keyword: str) -> list:
    matches = []

    for root, _, files in os.walk(directory):

        for file in files:

            file_path = os.path.join(root, file)

            try:
                with open(file_path, "r", encoding="utf-8") as f:

                    if keyword.lower() in f.read().lower():
                        matches.append(os.path.basename(file_path))

            except Exception:
                pass

    return matches


@mcp.tool()
def batch_process(files: list) -> list:
    results = []

    for file in files:

        if os.path.exists(file):

            results.append(
                {
                    "file": file,
                    "status": "processed"
                }
            )

        else:

            results.append(
                {
                    "file": file,
                    "status": "not_found"
                }
            )

    return results


@mcp.tool()
def watch_directory(directory: str) -> dict:

    if not os.path.exists(directory):

        return {
            "status": "directory_not_found"
        }

    return {
        "status": "watching",
        "directory": directory,
        "files": os.listdir(directory)
    }


# Compatibility wrapper for legacy tests
class FileSystemMCPServer:

    def __init__(self, root_path="."):
        self.root_path = root_path

    def read_file(self, path):
        if not os.path.isabs(path):
            path = os.path.join(self.root_path, path)

        return read_file(path)

    def list_directory(self, path):
        if not os.path.isabs(path):
            path = os.path.join(self.root_path, path)

        return list_directory(path)

    def search_files(self, directory, keyword):
        if not os.path.isabs(directory):
            directory = os.path.join(
                self.root_path,
                directory
            )

        return search_files(
            directory,
            keyword
        )

    def batch_process(self, files):

        results = []

        for file in files:

            full_path = os.path.join(
                self.root_path,
                file
            )

            if os.path.exists(full_path):

                results.append(
                    {
                        "file": file,
                        "status": "processed"
                    }
                )

            else:

                results.append(
                    {
                        "file": file,
                        "status": "not_found"
                    }
                )

        return results

    def watch_directory(
        self,
        directory,
        poll_interval=1.0
    ):

        full_path = os.path.join(
            self.root_path,
            directory
        )

        seen = set(os.listdir(full_path))

        while True:

            current = set(os.listdir(full_path))

            new_files = current - seen

            if new_files:

                for file in new_files:

                    yield {
                        "event": "resume_added",
                        "file": f"./{file}"
                    }

                seen = current

            else:

                yield {
                    "status": "watching"
                }

            time.sleep(poll_interval)


if __name__ == "__main__":
    mcp.run()