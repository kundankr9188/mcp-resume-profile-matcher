from app.clients.mcp_client import MCPClient
from app.models.matching_model import MatchingModel
from app.tools.resume_parser import ResumeParser


class MatchingAgent:

    def __init__(self, mcp_client: MCPClient):

        self.mcp_client = mcp_client

        self.parser = ResumeParser()

        self.model = MatchingModel()

    async def connect(self):

        return await self.mcp_client.connect()

    def match_resume_to_job(
        self,
        resume_text: str,
        job_description: str
    ) -> dict:

        resume = self.parser.parse(
            resume_text
        )

        return self.model.score_match(
            resume,
            job_description
        )

    async def match_resume_file_to_job(
        self,
        resume_path: str,
        job_description: str
    ) -> dict:

        result = await self.mcp_client.call_tool(
            "read_file",
            {
                "path": resume_path
            }
        )

        if getattr(result, "isError", False):

            return {
                "error": str(result)
            }

        resume_text = ""

        if hasattr(result, "content"):

            for item in result.content:

                if hasattr(item, "text"):

                    resume_text += item.text

        resume = self.parser.parse(
            resume_text
        )

        return self.model.score_match(
            resume,
            job_description
        )