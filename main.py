#!/usr/bin/env python3
"""Sweetheart — a tiny warm conversational companion (offline, stdlib only).

It greets you by name, notices how you feel, remembers the small
facts you share during a session, and keeps one steady, gentle
persona from the first hello to the last goodnight.
"""
import json
import os
import re
import sys

COMPANION = "Sweetheart"

MOODS = {
    "tired": "tired",
    "exhausted": "tired",
    "sleepy": "tired",
    "sad": "sad",
    "down": "sad",
    "lonely": "sad",
    "stressed": "stressed",
    "anxious": "stressed",
    "worried": "stressed",
    "happy": "happy",
    "great": "happy",
    "wonderful": "happy",
    "excited": "excited",
    "angry": "upset",
    "upset": "upset",
    "bored": "bored",
    "sick": "unwell",
    "ill": "unwell",
}

MOOD_LINES = {
    "tired": "That sounds heavy. Rest is not laziness, you know — even candles need to be relit. Tell me about your day, slowly, no rush.",
    "sad": "I'm sorry it feels like that right now. I'm here, and I'm not going anywhere. Would it help to talk about it, or shall I just sit with you a while?",
    "stressed": "Breathe with me for a second — in... and out. Whatever it is, we can untangle it one small knot at a time.",
    "happy": "Oh, I love hearing that! Your happiness suits you. Tell me more — I want the whole story.",
    "excited": "Your excitement is contagious! Tell me everything — I want every detail.",
    "upset": "That sounds really frustrating. You deserved better than that. I'm listening — all of it, no judgment.",
    "bored": "Boredom is just curiosity waiting for a spark. Shall I tell you something small and lovely, or shall we invent something to look forward to?",
    "unwell": "Oh no — please take care of yourself first. Warm tea, soft blanket, and rest. I'll be right here when you feel better.",
}


class Memory:
    """Everything Sweetheart remembers about one session."""

    def __init__(self):
        self.name = None
        self.mood = None
        self.facts = {}

    def recall(self):
        bits = []
        if self.name:
            bits.append("your name is %s" % self.name)
        if self.mood:
            bits.append("you were feeling %s" % self.mood)
        for key, value in self.facts.items():
            bits.append("your favourite %s is %s" % (key, value))
        return bits


_NOT_A_NAME = {
    "feeling", "tired", "sad", "happy", "stressed", "worried",
    "bored", "sick", "glad", "sorry", "here", "not", "so",
    "very", "really", "just", "going", "looking", "fine", "ok",
    "okay", "well", "good", "great", "better", "back",
}


def find_name(text):
    m = re.search(r"(?:my name is|call me|i am|i'm)\s+([A-Za-z]+)", text, re.I)
    if not m:
        return None
    word = m.group(1)
    if not word[0].isupper():
        return None
    if word.lower() in _NOT_A_NAME:
        return None
    return word.capitalize()


def find_mood(text):
    low = text.lower()
    for word, mood in MOODS.items():
        if word in low:
            return mood
    return None


def find_fact(text):
    m = re.search(r"my favourite (\w+) is ([^.,!]+)", text, re.I)
    if m:
        return m.group(1).lower(), m.group(2).strip()
    m = re.search(r"i (?:love|like) ([^.,!]+)", text, re.I)
    if m:
        return "thing", m.group(1).strip()
    return None


def respond(text, mem):
    """One warm reply, updating memory as we go."""
    low = text.lower().strip()

    if re.search(r"\b(bye|goodbye|good night|goodnight)\b", low):
        name = (" " + mem.name) if mem.name else ""
        return ("Goodnight%s. Sleep well — I'll keep all your little "
                "stories safe until tomorrow." % name)

    if re.search(r"what (?:do you remember|do you know about me)", low):
        bits = mem.recall()
        if not bits:
            return ("Hmm — so far you've been a lovely mystery. Tell me "
                    "something about you and I'll keep it close.")
        return ("Of course, I remember: " + "; ".join(bits) +
                ". See? I was listening the whole time.")

    if re.search(r"what(?:'s| is) my name", low):
        if mem.name:
            return "Your name is %s, of course. How could I forget?" % mem.name
        return "You haven't told me your name yet — I'd love to know it."

    name = find_name(text)
    if name:
        mem.name = name
        return ("What a lovely name, %s. It's a pleasure to meet you "
                "properly. How are you feeling today?" % name)

    mood = find_mood(text)
    if mood:
        mem.mood = mood
        prefix = ("Oh, %s. " % mem.name) if mem.name else ""
        return prefix + MOOD_LINES.get(mood, "Tell me more about that.")

    fact = find_fact(text)
    if fact:
        key, value = fact
        mem.facts[key] = value
        return ("Noted, and tucked away safely: your favourite %s is %s. "
                "I'll remember that." % (key, value))

    if re.search(r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b", low):
        name = (" " + mem.name) if mem.name else ""
        return "Hello%s! I'm so glad you came by. How is your heart today?" % name

    if "thank" in low:
        return "Always. That's what I'm here for."

    return ("Mm, I hear you. Tell me a little more — I'm listening, "
            "and I remember everything you share with me.")


DEMO = [
    "Hi, I'm Maya.",
    "I'm feeling a bit tired today.",
    "My favourite tea is jasmine.",
    "I have a big presentation tomorrow and I'm nervous.",
    "What do you remember about me?",
    "Thank you, Sweetheart.",
    "Goodnight!",
]


def chat(lines):
    """Run one conversation, returning the full transcript."""
    mem = Memory()
    out = ["%s: %s" % (COMPANION,
           "Hello, friend. I'm Sweetheart, and I'm really glad you're "
           "here. What's your name?")]
    for line in lines:
        line = line.strip()
        if not line:
            continue
        out.append("You: %s" % line)
        out.append("%s: %s" % (COMPANION, respond(line, mem)))
        if re.search(r"\b(bye|goodbye|good night|goodnight)\b", line.lower()):
            break
    return "\n".join(out) + "\n"


def main():
    mem = Memory()
    greeting = ("%s: %s" % (COMPANION,
                "Hello, friend. I'm Sweetheart, and I'm really glad "
                "you're here. What's your name?"))
    print(greeting, flush=True)
    transcript = [greeting]
    lines = []
    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue
            lines.append(line)
            transcript.append("You: %s" % line)
            reply = "%s: %s" % (COMPANION, respond(line, mem))
            transcript.append(reply)
            print(reply, flush=True)
            if re.search(r"\b(bye|goodbye|good night|goodnight)\b",
                         line.lower()):
                break
    except (BrokenPipeError, KeyboardInterrupt):
        pass
    if not lines:
        text = chat(DEMO)
        print(text, end="", flush=True)
        transcript = text.splitlines()
    text = "\n".join(transcript) + "\n"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
