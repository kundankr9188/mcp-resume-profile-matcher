import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
sys.path.insert(0, root)
from filesystem_mcp_server import FileSystemMCPServer
from app.clients.mcp_client import MCPClient
from app.agents.matching_agent import MatchingAgent

server = FileSystemMCPServer('app/data')
client = MCPClient(server)
print('connect:', client.connect())
print('tools:', client.list_tools())
resume = client.call_tool('read_file', {'path': 'resumes/resume1.txt'})
jd = client.call_tool('read_file', {'path': 'jobs/frontend_developer_jd.txt'})
print('resume result type:', type(resume))
print('jd result type:', type(jd))
if isinstance(resume, dict) and 'error' in resume:
    print('resume error:', resume)
elif isinstance(jd, dict) and 'error' in jd:
    print('jd error:', jd)
else:
    agent = MatchingAgent(client)
    result = agent.match_resume_to_job(resume, jd)
    print('match result:', result)
