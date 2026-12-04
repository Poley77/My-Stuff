#!/usr/bin/env python3
"""Marketing Experiment Machine — Multi-agent marketing campaign pipeline."""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-6"


def call_claude(role: str, task: str) -> str:
    """Call Claude with a cached system role and variable task, streaming for long outputs."""
    with client.messages.stream(
        model=MODEL,
        max_tokens=8192,
        system=[
            {
                "type": "text",
                "text": role,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": task}],
    ) as stream:
        response = stream.get_final_message()
        for block in response.content:
            if block.type == "text":
                return block.text
    return ""


product = "Hexagate"
audience = "SecOps Managers"

# 1. STRATEGIST AGENT
print("[1/5] Strategist Agent running...")
strategist_output = call_claude(
    role="You are a senior product marketing strategist.",
    task=(
        f"Product: {product}\nAudience: {audience}\n\n"
        "Generate 5 distinct marketing campaign ideas. For each idea provide:\n"
        "1. Campaign name\n"
        "2. Core message / positioning angle\n"
        "3. Primary channel recommendation\n"
        "4. Why this would resonate with the target audience\n\n"
        "Be specific, strategic, and avoid generic platitudes."
    ),
)
print("[1/5] Strategist complete.\n")

# 2. CREATIVE AGENT
print("[2/5] Creative Agent running...")
creative_output = call_claude(
    role="You are a sharp, modern marketing copywriter. Tone: bold, clear, non-generic.",
    task=(
        f"Here are 5 campaign ideas:\n\n{strategist_output}\n\n"
        "For each campaign, generate:\n"
        "1. Hook (one punchy sentence that stops the scroll)\n"
        "2. Headline (5–8 words max)\n"
        "3. Body copy (2–3 sentences, no fluff)\n"
        "4. CTA (one clear action)\n\n"
        "Write as if the audience will see this tomorrow."
    ),
)
print("[2/5] Creative complete.\n")

# 3. AUDIENCE SIMULATOR + ROAST
print("[3/5] Audience Simulator running...")
audience_output = call_claude(
    role="You are simulating realistic audience reactions to marketing campaigns.",
    task=(
        f"Here are campaigns and content:\n\n{creative_output}\n\n"
        f"Simulate reactions from 3 types of {audience}:\n"
        "1. Skeptical user (been burned before, seen all the buzzwords)\n"
        "2. Curious evaluator (open but needs proof)\n"
        "3. Champion (already sold, looking for ammo to share internally)\n\n"
        "For each campaign, give a 1–2 sentence reaction from each persona."
    ),
)
print("[3/5] Audience simulation complete.")
print("[3/5] Roast Agent running...")
roast_output = call_claude(
    role="You are a brutally honest marketing critic with zero patience for filler.",
    task=(
        "Be brutally honest. For each campaign below, answer:\n"
        "- Why would this fail?\n"
        "- What feels weak, cringe, or unclear?\n"
        "- What claim would a skeptic immediately challenge?\n\n"
        f"{creative_output}"
    ),
)
print("[3/5] Roast complete.\n")

# 4. PRIORITIZATION AGENT
print("[4/5] Prioritization Agent running...")
prioritizer_output = call_claude(
    role="You are a growth lead responsible for prioritizing marketing experiments.",
    task=(
        "Evaluate the following campaigns using audience reactions and roast feedback.\n\n"
        f"Audience reactions:\n{audience_output}\n\n"
        f"Roast feedback:\n{roast_output}\n\n"
        "Score each campaign 1–10 on:\n"
        "- Resonance (will the audience actually care?)\n"
        "- Credibility (does it hold up to scrutiny?)\n"
        "- Testability (can we run a quick experiment to validate?)\n\n"
        "Rank the top 2 campaigns and explain why they beat the rest."
    ),
)
print("[4/5] Prioritization complete.\n")

# 5. IMPROVEMENT AGENT
print("[5/5] Improvement Agent running...")
final_output = call_claude(
    role="You are an elite product marketer who refines campaigns to their sharpest form.",
    task=(
        f"Here are the top 2 ranked campaigns:\n\n{prioritizer_output}\n\n"
        "For each of the top 2, deliver a final polished version:\n"
        "1. Revised hook\n"
        "2. Revised headline\n"
        "3. Revised body copy\n"
        "4. Revised CTA\n"
        "5. One A/B test variant (change one element and explain the hypothesis)\n\n"
        "Make every word earn its place."
    ),
)
print("[5/5] Improvement complete.\n")

print("=" * 60)
print("=== FINAL CAMPAIGNS ===")
print("=" * 60)
print(final_output)
