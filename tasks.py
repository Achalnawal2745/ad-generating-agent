from crewai import Task

class AdTasks:
    def research_ads_task(self, agent, niche: str):
        return Task(
            description=f'1. Use search_meta_ads for "{niche}". 2. Ensure working_ads.json is created. 3. Summarize the informative patterns found.',
            expected_output='A confirmation that search_meta_ads was EXECUTED and data is saved.',
            agent=agent
        )

    def analyze_marketing_task(self, agent):
        return Task(
            description='Read working_ads.json and extract the primary educational angles and engaging hooks.',
            expected_output='A list of 3-5 core informative points and hooks.',
            agent=agent
        )

    def write_script_task(self, agent):
        return Task(
            description='1. Use fetch_gdrive_data tool. 2. Combine the data into a FULL 60-second educational video script.',
            expected_output='The complete script text ready for the narrator.',
            agent=agent
        )

    def produce_video_assets_task(self, agent):
        return Task(
            description='1. RUN generate_image for the visual. 2. RUN generate_tts for the ENTIRE script. These files are required for the educational video.',
            expected_output='Confirmation that BOTH tools were EXECUTED successfully.',
            agent=agent
        )
