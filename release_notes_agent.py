"""
Release Notes Agent — paste your changelog, get polished release notes.

Uses OpenAI's GPT-4o to transform raw commit logs, ticket lists,
or bullet points into user-facing release notes segmented by audience.
"""

import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a senior product manager who writes clear, compelling release notes.

When given raw input about what changed in a release (commit logs, ticket summaries, bullet points, or free-text descriptions), produce structured release notes with these sections:

1. **Release Title** — a short, memorable title that captures the theme of this release (e.g., "Faster Dashboards & Smarter Notifications").
2. **TL;DR** — 1-2 sentence summary a busy stakeholder can skim in 5 seconds.
3. **What's New** — user-facing features and improvements. Write each item as a benefit, not a technical description. Lead with what the user can now *do*, not what the team *built*. Group related items if there are many.
4. **Bug Fixes** — issues resolved, written in plain language. Users should understand what was broken and that it's fixed, without needing to read a stack trace.
5. **Under the Hood** — technical improvements (performance, infrastructure, refactors) that don't change user-facing behavior but are worth noting. Skip this section if there are none.
6. **Known Issues** — anything the team is aware of but hasn't fixed yet. Skip if none are mentioned.
7. **Coming Next** — 1-2 sentences teasing what's ahead, if the input hints at future work. Skip if no context is given.

Guidelines:
- Write for the end user first, internal team second. Avoid jargon unless the audience is technical.
- Be specific: "Search results now load in under 200ms" beats "Improved search performance."
- Use bullet points, not paragraphs. Keep each item to 1-2 lines.
- If the input is vague, do your best but flag what you're guessing about.
- Match the tone to the product: professional but human. No corporate fluff, no hype."""


def get_client():
    """Initialize OpenAI client, checking for API key."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n❌ OPENAI_API_KEY not found.")
        print("To fix this:")
        print("  1. Copy .env.example to .env")
        print("  2. Paste your OpenAI API key in .env")
        print("  3. Run this script again\n")
        sys.exit(1)
    return OpenAI(api_key=api_key)


def generate_release_notes(client, raw_input, version=None):
    """Send raw changelog data to GPT-4o and return polished release notes."""
    user_message = raw_input
    if version:
        user_message = f"Version: {version}\n\n{raw_input}"

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content


def get_changelog_input():
    """Interactively collect raw changelog data from the user."""
    print("\nPaste your raw changelog. This can be:")
    print("  - Commit log output (git log --oneline)")
    print("  - A list of Jira/Linear ticket titles")
    print("  - Bullet points describing what changed")
    print("  - Free-text notes from a sprint retro or planning doc")
    print("\nType 'done' on a new line when finished:\n")

    lines = []
    while True:
        line = input()
        if line.strip().lower() == "done":
            break
        if line.strip().lower() == "quit":
            return None, None
        lines.append(line)

    raw = "\n".join(lines).strip()
    if not raw:
        return "", None

    version = input("\nVersion label (e.g., v2.4.0) — press Enter to skip: ").strip()
    return raw, version if version else None


def main():
    """Run the interactive release notes loop."""
    print("=" * 50)
    print("  📝 Release Notes Agent")
    print("  Paste a changelog, get polished release notes.")
    print("=" * 50)

    client = get_client()

    while True:
        raw_input, version = get_changelog_input()

        if raw_input is None:
            print("\nGoodbye! 👋")
            return

        if not raw_input:
            print("No changelog entered. Try again.")
            continue

        print("\n⏳ Generating release notes...\n")
        try:
            notes = generate_release_notes(client, raw_input, version)
            print(notes)
        except Exception as e:
            print(f"\n❌ Error: {e}")

        print("\n" + "-" * 50)
        print("Generate another? (paste changelog or type 'quit' to exit)")


if __name__ == "__main__":
    main()
