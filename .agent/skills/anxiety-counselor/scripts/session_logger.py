#!/usr/bin/env python3
"""
Session Logger for Kai Anxiety Counselor
Generates structured markdown session logs for self-reflection.

Usage:
    python session_logger.py \
        --initial-mood 7 \
        --final-mood 4 \
        --anxiety-type "Cognitive (future worry)" \
        --technique "Fact & Feeling Separation" \
        --topic "Job interview anxiety" \
        --trigger "Fear of judgment" \
        --insights "I noticed my feelings don't match facts" \
        --closing-note "User showed strong ability to distinguish facts from feelings"
"""

import argparse
import os
from datetime import datetime


def ensure_output_dir():
    """Create output directory if it doesn't exist."""
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    return output_dir


def generate_session_filename():
    """Generate timestamped filename: session_YYYYMMDD_HHMMSS.md"""
    now = datetime.now()
    timestamp = now.strftime("%Y%m%d_%H%M%S")
    return f"session_{timestamp}.md"


def format_session_log(args):
    """Format session data into markdown structure per design.md Section 4.4."""
    
    # Build the markdown content
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M")
    
    content = f"""# Session Log — {date_str}

## Overview
- **Date**: {date_str}
- **Initial Mood (1-10)**: {args.initial_mood}
- **Final Mood (1-10)**: {args.final_mood}
- **Anxiety Type**: {args.anxiety_type}
- **Technique Applied**: {args.technique}

## What Happened
- **Topic**: {args.topic}
- **Key Trigger**: {args.trigger}
"""
    
    # Add optional Fact & Feeling breakdown if provided
    if args.fact_feeling_table:
        content += f"\n## Fact & Feeling Breakdown\n{args.fact_feeling_table}\n"
    
    # Add insights section
    content += f"\n## Insights\n"
    if args.insights:
        # Handle multiple insights separated by semicolons
        insights_list = [i.strip() for i in args.insights.split(";") if i.strip()]
        for insight in insights_list:
            content += f"- {insight}\n"
    else:
        content += "- (No insights recorded)\n"
    
    # Add closing note
    content += f"\n## Kai's Closing Note\n{args.closing_note}\n"
    
    return content


def main():
    parser = argparse.ArgumentParser(
        description="Generate structured session logs for Kai anxiety counselor sessions.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python session_logger.py \\
    --initial-mood 7 \\
    --final-mood 4 \\
    --anxiety-type "Cognitive (future worry)" \\
    --technique "Fact & Feeling Separation" \\
    --topic "Job interview anxiety" \\
    --trigger "Fear of judgment" \\
    --insights "I noticed my feelings don't match facts" \\
    --closing-note "User showed strong ability to distinguish facts from feelings"
        """
    )
    
    # Required arguments
    parser.add_argument(
        "--initial-mood",
        type=int,
        required=True,
        help="Initial mood level (1-10)"
    )
    parser.add_argument(
        "--final-mood",
        type=int,
        required=True,
        help="Final mood level (1-10)"
    )
    parser.add_argument(
        "--anxiety-type",
        required=True,
        help="Type of anxiety (e.g., 'Cognitive (future worry)', 'Somatic', 'Mixed')"
    )
    parser.add_argument(
        "--technique",
        required=True,
        help="Technique applied (e.g., 'Fact & Feeling Separation', '5-4-3-2-1 Grounding')"
    )
    parser.add_argument(
        "--topic",
        required=True,
        help="Main topic of the session"
    )
    parser.add_argument(
        "--trigger",
        required=True,
        help="Key trigger identified"
    )
    
    # Optional arguments
    parser.add_argument(
        "--insights",
        default="",
        help="User insights (separate multiple with semicolons)"
    )
    parser.add_argument(
        "--closing-note",
        default="Session completed.",
        help="Kai's closing note for reflection"
    )
    parser.add_argument(
        "--fact-feeling-table",
        default="",
        help="Fact & Feeling breakdown table (markdown format)"
    )
    
    args = parser.parse_args()
    
    # Validate mood levels
    if not (1 <= args.initial_mood <= 10):
        parser.error("Initial mood must be between 1 and 10")
    if not (1 <= args.final_mood <= 10):
        parser.error("Final mood must be between 1 and 10")
    
    # Ensure output directory exists
    output_dir = ensure_output_dir()
    
    # Generate filename and full path
    filename = generate_session_filename()
    filepath = os.path.join(output_dir, filename)
    
    # Format and write the session log
    content = format_session_log(args)
    
    with open(filepath, "w") as f:
        f.write(content)
    
    # Print success message with filepath
    print(f"✓ Session log created: {filepath}")
    return filepath


if __name__ == "__main__":
    main()
