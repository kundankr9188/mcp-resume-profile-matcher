# MCP Design

This document describes the architecture of the MCP Resume Profile Matcher.

## Components

- `MatchingAgent` - orchestrates resume parsing and matching
- `FileSystemMCPServer` - provides filesystem access for MCP data
- `MatchingModel` - computes a match score
- `GraphBuilder` - builds a representation of the job description
