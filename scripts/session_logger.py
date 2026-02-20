import argparse
import os
from datetime import datetime
import shutil

def format_transcript(transcript_text):
    """
    Formats the raw transcript text into a conversational markdown format.
    """
    return transcript_text

def main():
    parser = argparse.ArgumentParser(description="Log counseling session")
    parser.add_argument("--initial-mood", type=str, required=True, help="Initial mood rating (1-10)")
    parser.add_argument("--final-mood", type=str, required=True, help="Final mood rating (1-10)")
    
    # Emotion fields (Backward compatibility: anxiety-type maps to primary-emotion)
    parser.add_argument("--anxiety-type", type=str, required=False, help="[Deprecated] Identified anxiety type")
    parser.add_argument("--primary-emotion", type=str, required=False, help="Primary emotion identified")
    parser.add_argument("--secondary-emotion", type=str, required=False, help="Secondary/Underlying emotion")
    
    # Technique fields
    parser.add_argument("--technique", type=str, required=True, help="Technique applied")
    parser.add_argument("--technique-framework", type=str, required=False, help="Therapeutic framework (CBT, ACT, etc.)")
    
    parser.add_argument("--insights", type=str, required=True, help="Key insights/takeaways")
    parser.add_argument("--transcript-file", type=str, required=True, help="Path to file containing session transcript")

    args = parser.parse_args()

    # Logic for emotion mapping
    primary_emotion = args.primary_emotion or args.anxiety_type or "Unknown"
    secondary_emotion = args.secondary_emotion
    framework = args.technique_framework or "General"

    # Read transcript
    try:
        with open(args.transcript_file, 'r', encoding='utf-8') as f:
            transcript = f.read()
    except Exception as e:
        transcript = f"Error reading transcript: {e}"

    # Generate timestamp and filenames
    now = datetime.now()
    timestamp_str = now.strftime("%Y%m%d_%H%M%S")
    date_str = now.strftime("%Y-%m-%d")
    filename = f"Counseling_Session_{timestamp_str}.md"

    # Content Structure
    content = f"""# Counseling Session Log - {date_str}

## Session Summary
- **Date**: {now.strftime("%Y-%m-%d %H:%M:%S")}
- **Initial Mood**: {args.initial_mood}/10
- **Final Mood**: {args.final_mood}/10
- **Primary Emotion**: {primary_emotion}
"""

    if secondary_emotion:
        content += f"- **Secondary Emotion**: {secondary_emotion}\n"

    content += f"""- **Framework**: {framework}
- **Technique Used**: {args.technique}

## Key Insights & Takeaways
{args.insights}

## Session Transcript
{transcript}
"""

    # Define paths
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(project_root, "output")
    
    # User's Obsidian Vault path (inferred)
    obsidian_vault_path = "/Users/data_nomad/Documents/DailyLog"
    obsidian_counseling_dir = os.path.join(obsidian_vault_path, "Counseling")

    # Create directories
    os.makedirs(output_dir, exist_ok=True)
    
    # path for project output
    project_output_path = os.path.join(output_dir, filename)
    
    # Write to project output
    with open(project_output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Session log saved to: {project_output_path}")

    # Write to Obsidian if vault exists
    if os.path.exists(obsidian_vault_path):
        os.makedirs(obsidian_counseling_dir, exist_ok=True)
        obsidian_output_path = os.path.join(obsidian_counseling_dir, filename)
        with open(obsidian_output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Session log saved to Obsidian: {obsidian_output_path}")
    else:
        print(f"Obsidian vault not found at {obsidian_vault_path}. Skipping copy.")
        # Fallback: Try Documents/Counseling
        fallback_dir = "/Users/data_nomad/Documents/Counseling"
        os.makedirs(fallback_dir, exist_ok=True)
        fallback_path = os.path.join(fallback_dir, filename)
        with open(fallback_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Session log saved to: {fallback_path}")

    # Clean up temp file
    # os.remove(args.transcript_file) # Optional: keep for debugging or let agent handle it

if __name__ == "__main__":
    main()
