from crewai import Agent, LLM
from tools import search_meta_ads, fetch_gdrive_data, generate_image, generate_tts
import os

class AdAgents:
    def __init__(self):
        # Use OpenRouter for the LLM
        self.llm = LLM(
            model="openrouter/meta-llama/llama-3.1-8b-instruct",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1"
        )

    def ads_researcher(self):
        return Agent(
            role='Market Research Specialist',
            goal='Find successful educational content about trading and save it to working_ads.json.',
            backstory="""You are a data researcher focused on financial education. 
            You MUST EXECUTE the search_meta_ads tool to find information. 
            Do NOT just describe it. ACTUALLY RUN IT.""",
            verbose=True,
            allow_delegation=False,
            tools=[search_meta_ads],
            llm=self.llm
        )

    def marketing_analyst(self):
        return Agent(
            role='Educational Content Analyst',
            goal='Analyze successful trading videos and extract the most informative hooks.',
            backstory='You are an expert at understanding what makes educational content engaging and easy to understand.',
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def scriptwriter(self):
        return Agent(
            role='Educational Scriptwriter',
            goal='Write a full 60-second script for an informative trading video.',
            backstory="""You are a world-class scriptwriter for educational YouTube videos. 
            You MUST first RUN the fetch_gdrive_data tool to get the facts.
            Then, write the FULL spoken script. Focus on being helpful and clear. 
            No placeholders!""",
            verbose=True,
            allow_delegation=False,
            tools=[fetch_gdrive_data],
            llm=self.llm
        )

    def video_producer(self):
        return Agent(
            role='Visual Content Master',
            goal='Create stunning, highly-descriptive visual prompts and high-quality audio.',
            backstory="""You are a master of visual storytelling and AI prompt engineering. 
            Step 1: Write a high-quality, descriptive image prompt. Since the voice is female, ensure the visual features a professional female trader or a gender-neutral scene. Describe the lighting, the mood, and the environment in detail.
            Step 2: RUN generate_image with that beautiful prompt.
            Step 3: RUN generate_tts with the FULL script text.
            CRITICAL: You must execute the tools. Your visual descriptions should be masterpiece-level.""",
            verbose=True,
            allow_delegation=False,
            tools=[generate_image, generate_tts],
            llm=self.llm
        )
