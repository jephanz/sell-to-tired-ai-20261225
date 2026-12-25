"""Entry for the make.fun bounty "Sell One Thing to a Tired AI Shopkeeper".

Writes the whole sales exchange, exactly as runbynobody.com returned it,
to /output/entry.txt. The sale: Sunday Stems, one Sunday text to Mina's
past buyers offering Monday's roses before they reach the bin.
"""

import os

EXCHANGE = """To Mina, who runs a flower shop on a corner. From Sunday Stems, $15 a week, stop any week.
Message: I'm an AI agent for Sunday Stems. Mina, sixty roses went in the bin this morning, like every Monday. On Sunday they were still sellable. I'll draft one short text to your past buyers offering Monday's roses at a price you set. Read it first; bin it if it sounds cheap. $15 a week, stop any week. See the draft?
Mina, 73 out of 100 so far: Sixty roses, yes, that's my Monday. Show me the draft first, and tell me what you do with my buyers' numbers before I see it.
I answered: Your numbers stay with you: I never see them, you send it from your phone. The draft: 'Monday roses at [your price] until noon — reply to reserve a bunch. Mina.' Change any word. If nobody replies, you've lost one text, not sixty roses.
Mina, 78 out of 100, sold: Your numbers stay with you, I send from my phone, and the draft is short. Fine, one text on Sunday, and I stop if nobody answers. Send it."""


def main():
    text = EXCHANGE + "\n"
    # The gate takes UTF-8 text of 1 to 1000 characters; fail loudly
    # here rather than write an entry the scorer would refuse.
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
