# MCP Resume Profile Matcher

## Overview

MCP Resume Profile Matcher is an AI-powered resume matching system that demonstrates the use of the Model Context Protocol (MCP) for standardized tool communication.

The project replaces custom file system tools with an MCP-compliant server and integrates a LangGraph-style matching agent through an MCP client. The agent can discover available tools, read resumes, search files, process multiple resumes, monitor directories, and calculate resume-to-job-description matching scores.

---

## Learning Objectives

* Understand Model Context Protocol (MCP)
* Replace custom tools with MCP servers
* Implement standardized tool interfaces
* Build production-ready MCP-enabled systems
* Integrate agents with external MCP resources

---

## Project Architecture

```text
User
  │
  ▼
Matching Agent
  │
  ▼
MCP Client
  │
JSON-RPC 2.0
  │
  ▼
Filesystem MCP Server
  │
  ├── read_file
  ├── list_directory
  ├── search_files
  ├── batch_process
  └── watch_directory
  │
  ▼
Resume Files / Job Descriptions
```

---

## Project Structure

```text
mcp-resume-profile-matcher
│
├── filesystem_mcp_server.py
├── README.md
├── requirements.txt
│
├── app
│   ├── agents
│   │   └── matching_agent.py
│   ├── clients
│   │   └── mcp_client.py
│   ├── config
│   ├── data
│   │   ├── jobs
│   │   └── resumes
│   ├── models
│   │   └── matching_model.py
│   ├── tools
│   │   └── resume_parser.py
│   └── workflows
│       └── graph_builder.py
│
├── diagrams
│   ├── architecture.png
│   └── workflow.png
│
├── docs
│   ├── MCP_Design.md
│   ├── API_Examples.md
│   └── Assignment_Report.md
│
├── examples
│
├── logs
│
└── tests
    ├── test_mcp_server.py
    ├── test_batch_processing.py
    └── test_matching_agent.py
```

---

## Features

### MCP Server

The filesystem MCP server exposes the following tools:

* read_file(path)
* list_directory(path)
* search_files(directory, keyword)
* batch_process(files)
* watch_directory(directory)

### MCP Client

The MCP client:

* Connects to MCP server using stdio transport
* Performs tool discovery
* Executes MCP tools
* Supports JSON-RPC communication

### Matching Agent

The matching agent:

* Connects to MCP resources
* Reads resumes through MCP tools
* Parses resume content
* Matches resumes against job descriptions
* Generates matching scores

---

## MCP Tools

### read_file

Reads the contents of a file.

Example:

```python
await client.call_tool(
    "read_file",
    {"path": "app/data/resumes/resume1.txt"}
)
```

### list_directory

Lists all files in a directory.

Example:

```python
await client.call_tool(
    "list_directory",
    {"path": "app/data/resumes"}
)
```

### search_files

Searches files containing a keyword.

Example:

```python
await client.call_tool(
    "search_files",
    {
        "directory": "app/data/resumes",
        "keyword": "Python"
    }
)
```

### batch_process

Processes multiple files in a single request.

Example:

```python
await client.call_tool(
    "batch_process",
    {
        "files": [
            "resume1.txt",
            "resume2.txt"
        ]
    }
)
```

### watch_directory

Monitors directories for newly added resumes.

Example:

```python
await client.call_tool(
    "watch_directory",
    {
        "directory": "app/data/resumes"
    }
)
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd mcp-resume-profile-matcher
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

### Test MCP Client Connection

```bash
python -m scripts.test_mcp_client
```

Expected Output:

```text
Connected
Available Tools:
- read_file
- list_directory
- search_files
- batch_process
- watch_directory
```

---

### Run Resume Matching Demo

```bash
python -m scripts.demo_matching
```

Example Output:

```python
{
    "score": 33,
    "matched_skills": ["java"],
    "missing_skills": ["python", "sql"]
}
```

---

## Running Tests

Execute all unit tests:

```bash
python -m pytest tests
```

Expected Result:

```text
=====================
6 passed
=====================
```

---

## Workflow

```text
Start
  │
  ▼
Connect MCP Client
  │
  ▼
Discover MCP Tools
  │
  ▼
Read Resume via MCP
  │
  ▼
Parse Resume
  │
  ▼
Compare with Job Description
  │
  ▼
Generate Match Score
  │
  ▼
Return Result
```

---

## Assignment Requirements Covered

### Part A – MCP Server Implementation

✔ Filesystem tools converted to MCP tools

✔ JSON-RPC 2.0 communication

✔ Resource discovery

✔ Configuration support

✔ Error handling

✔ batch_process()

✔ watch_directory()

---

### Part B – Agent Refactoring

✔ Custom tools replaced by MCP tools

✔ MCP client integration

✔ Agent uses MCP resources

✔ Cleaner architecture

---

## Test Results

```text
6/6 Tests Passed
```

---

## Technologies Used

* Python 3.11
* MCP SDK (FastMCP)
* JSON-RPC 2.0
* LangGraph Architecture Concepts
* Pytest
* AsyncIO

---

## Author

Kundan Kumar

Airtribe MCP Assignment Submission
