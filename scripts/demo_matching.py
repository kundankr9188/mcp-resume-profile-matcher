import asyncio

from app.clients.mcp_client import MCPClient
from app.agents.matching_agent import MatchingAgent


async def main():

    client = MCPClient()

    await client.connect()

    agent = MatchingAgent(
        client
    )

    job_description = """
    Python
    SQL
    Java
    """

    result = await agent.match_resume_file_to_job(
        "app/data/resumes/resume1.txt",
        job_description
    )

    print(result)

    await client.close()


if __name__ == "__main__":
    asyncio.run(main())