import os
import time
from typing import Iterator, List, Union


class FileSystemMCPServer:
    def __init__(self, root_path: str):
        self.root_path = os.path.abspath(root_path)

    def _resolve_path(self, relative_path: str) -> str:
        full_path = os.path.abspath(os.path.join(self.root_path, relative_path))
        if os.path.commonpath([self.root_path, full_path]) != self.root_path:
            raise ValueError("Invalid path")
        return full_path

    def _error_response(self, message: str) -> dict[str, str]:
        return {"error": message}

    def read_file(self, path: str) -> Union[str, dict[str, str]]:
        try:
            full_path = self._resolve_path(path)
            with open(full_path, "r", encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            return self._error_response("File not found")
        except ValueError:
            return self._error_response("Invalid path")
        except OSError:
            return self._error_response("Unable to read file")

    def list_directory(self, path: str) -> Union[List[str], dict[str, str]]:
        try:
            full_dir = self._resolve_path(path)
            if not os.path.isdir(full_dir):
                return self._error_response("Directory not found")
            return [os.path.join(path, name) for name in os.listdir(full_dir)]
        except ValueError:
            return self._error_response("Invalid path")
        except OSError:
            return self._error_response("Unable to list directory")

    def search_files(self, directory: str, keyword: str) -> Union[List[str], dict[str, str]]:
        try:
            full_dir = self._resolve_path(directory)
            if not os.path.isdir(full_dir):
                return self._error_response("Directory not found")

            matches: List[str] = []
            for root, _, files in os.walk(full_dir):
                for filename in files:
                    file_path = os.path.join(root, filename)
                    try:
                        with open(file_path, "r", encoding="utf-8") as file:
                            if keyword.lower() in file.read().lower():
                                rel_path = os.path.relpath(file_path, self.root_path)
                                matches.append(rel_path)
                    except UnicodeDecodeError:
                        continue
            return matches
        except ValueError:
            return self._error_response("Invalid path")
        except OSError:
            return self._error_response("Unable to search files")

    def create_directory(self, path: str) -> dict[str, str]:
        try:
            full_path = self._resolve_path(path)
            os.makedirs(full_path, exist_ok=True)
            return {"status": "directory_created"}
        except ValueError:
            return self._error_response("Invalid path")
        except OSError:
            return self._error_response("Unable to create directory")

    def delete_file(self, path: str) -> dict[str, str]:
        try:
            full_path = self._resolve_path(path)
            if not os.path.isfile(full_path):
                return self._error_response("File not found")
            os.remove(full_path)
            return {"status": "file_deleted"}
        except ValueError:
            return self._error_response("Invalid path")
        except OSError:
            return self._error_response("Unable to delete file")

    def watch_directory(self, directory: str, poll_interval: float = 1.0) -> Iterator[dict[str, str]]:
        try:
            full_dir = self._resolve_path(directory)
            if not os.path.isdir(full_dir):
                yield self._error_response("Directory not found")
                return
        except ValueError:
            yield self._error_response("Invalid path")
            return
        except OSError:
            yield self._error_response("Unable to watch directory")
            return

        seen = set(os.listdir(full_dir))
        while True:
            time.sleep(poll_interval)
            current = set(os.listdir(full_dir))
            new_files = sorted(current - seen)
            for filename in new_files:
                seen.add(filename)
                yield {
                    "event": "resume_added",
                    "file": os.path.join(directory, filename),
                }

    def batch_process(self, files: List[str]) -> List[dict[str, str]]:
        results: List[dict[str, str]] = []
        for filename in files:
            try:
                full_path = self._resolve_path(filename)
                if os.path.isfile(full_path):
                    results.append({"file": filename, "status": "processed"})
                else:
                    results.append({"file": filename, "status": "not_found"})
            except ValueError:
                results.append({"file": filename, "status": "invalid_path"})
        return results

    def list_tools(self) -> dict:
        return {
            "tools": [
                "read_file",
                "search_files",
                "batch_process",
                "list_directory",
                "create_directory",
                "delete_file",
                "watch_directory",
            ]
        }

    # Maintain backward compatibility for existing list_files usage.
    def list_files(self, directory: str) -> Union[List[str], dict[str, str]]:
        return self.list_directory(directory)
