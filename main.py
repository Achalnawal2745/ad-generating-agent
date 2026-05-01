import os
import subprocess
import shutil
import requests
from dotenv import load_dotenv
from crewai import Crew, Process
from mutagen.mp3 import MP3

from agents import AdAgents
from tasks import AdTasks

def main():
    print("Loading environment variables...")
    load_dotenv()
    
    print("Initializing agents...")
    agents = AdAgents()
    researcher = agents.ads_researcher()
    analyst = agents.marketing_analyst()
    scriptwriter = agents.scriptwriter()
    producer = agents.video_producer()
    
    print("Initializing tasks...")
    tasks = AdTasks()
    research_task = tasks.research_ads_task(researcher, "crowdwisdomtrading.com trading data")
    analyze_task = tasks.analyze_marketing_task(analyst)
    write_task = tasks.write_script_task(scriptwriter)
    produce_task = tasks.produce_video_assets_task(producer)
    
    print("Creating the crew...")
    crew = Crew(
        agents=[researcher, analyst, scriptwriter, producer],
        tasks=[research_task, analyze_task, write_task, produce_task],
        process=Process.sequential,
        verbose=True
    )
    
    print("Starting the workflow...")
    result = crew.kickoff()
    
    print("\n\n################################################")
    print("CREW EXECUTION COMPLETE")
    print("################################################\n")
    print("FINAL RESULT:")
    print(result)
    
    # --- 🎬 🎬 Automatic Video Rendering ---
    print("\n🎬 Starting Automatic Video Rendering...")
    
    # 1. Prepare assets for Remotion
    remotion_dir = "remotion-ad-engine"
    public_dir = os.path.join(remotion_dir, "public")
    os.makedirs(public_dir, exist_ok=True)
    
    final_audio = "ad-audio.mp3"
    final_image = "ad-image.png"
    
    # Copy audio
    if os.path.exists("audio.mp3"):
        shutil.copy("audio.mp3", os.path.join(public_dir, final_audio))
        print("✅ Audio copied to remotion.")
    else:
        print("❌ Error: audio.mp3 not found!")
        
    # Download image
    image_url_file = "generated_image_url.txt"
    if os.path.exists(image_url_file):
        with open(image_url_file, "r") as f:
            url = f.read().strip()
            print(f"Downloading image from: {url}")
            try:
                img_data = requests.get(url, timeout=30).content
                with open(os.path.join(public_dir, final_image), 'wb') as h:
                    h.write(img_data)
                print("✅ Image downloaded to remotion.")
            except Exception as e:
                print(f"❌ Image download failed: {e}")

    # 2. Extract script for captions
    script_text = ""
    try:
        script_text = write_task.output.raw
    except:
        script_text = "Unlock your trading potential today!"

    # 3. Calculate Dynamic Duration
    duration_frames = 900 # Default 30s
    try:
        audio_path = os.path.join(public_dir, final_audio)
        if os.path.exists(audio_path):
            audio = MP3(audio_path)
            duration_seconds = audio.info.length
            # Remotion needs an integer for frames. 30fps * seconds.
            duration_frames = int(duration_seconds * 30) + 15 # Add 0.5s buffer
            print(f"🎵 Audio duration: {duration_seconds:.2f}s -> {duration_frames} frames")
    except Exception as e:
        print(f"⚠️ Could not calculate duration: {e}")

    # 4. Trigger Remotion Render
    print("Rendering .mp4 file (this may take a minute)...")
    import json
    render_props = {
        "durationInFrames": duration_frames,
        "scriptText": script_text
    }
    
    try:
        # Run npm install if node_modules doesn't exist
        if not os.path.exists(os.path.join(remotion_dir, "node_modules")):
            subprocess.run(["npm", "install"], cwd=remotion_dir, shell=True)
            
        # Run the render command with dynamic duration and script passed as props
        subprocess.run([
            "npx", "remotion", "render", "AdVideo", "out/final_ad.mp4",
            "--props", json.dumps(render_props),
            "--force"
        ], cwd=remotion_dir, shell=True)
        
        video_out = os.path.abspath(os.path.join(remotion_dir, "out", "final_ad.mp4"))
        if os.path.exists(video_out):
            print(f"\n✅ SUCCESS! Final video saved at: {video_out}")
        else:
            print("\n❌ Render failed: Output file not found.")
    except Exception as e:
        print(f"❌ Video rendering failed: {e}")

if __name__ == "__main__":
    main()
