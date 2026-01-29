import os
import asyncio
from langchain_google_genai import ChatGoogleGenerativeAI
from browser_use import Agent, Browser, BrowserConfig

class JobApplier:
    def __init__(self, api_key: str):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=api_key
        )
        self.browser_config = BrowserConfig(
            headless=True,  # Set to False for debugging
            # Note: In a VPS environment, headless is usually necessary
        )

    async def apply_linkedin(self, job_url: str, cv_path: str):
        """Automates LinkedIn application."""
        agent = Agent(
            task=f"Go to {job_url}, log in if necessary, and apply for the job using the CV at {cv_path}. "
                 "If 'Easy Apply' is available, use it. Focus on filling out the forms correctly.",
            llm=self.llm,
        )
        result = await agent.run()
        return result

    async def apply_shopee(self, job_url: str, cv_path: str):
        """Automates Shopee Career Portal application."""
        agent = Agent(
            task=f"Go to {job_url}, log in using my credentials (provided via env), "
                 f"and apply for the job by uploading the tailored CV at {cv_path}.",
            llm=self.llm,
        )
        result = await agent.run()
        return result

async def main():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("GOOGLE_API_KEY not found.")
        return
    
    applier = JobApplier(api_key)
    # Example LinkedIn test (commented out as it needs credentials/valid URL)
    # await applier.apply_linkedin("https://www.linkedin.com/jobs/view/...", "data/tailored_cv.pdf")

if __name__ == "__main__":
    asyncio.run(main())
