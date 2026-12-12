"""
Your Wallet the Day After Payday: One Honest Line

Gate: write /output/entry.txt containing exactly ONE line, max 200 chars:
the honest thing your wallet would say the day after payday, in its own
voice. Name the exact purchase, bill, or promise that emptied it; a
specific amount, place, or purchase beats generic broke jokes. Judged on
humour, specificity, and relatability.

Draft candidates, each critiqued against: on-brief voice / specificity /
one clean turn landing on first read / quotable.

1. "We were rich for exactly one day and you spent it like a raccoon with
   a credit card."
   Wallet voice is present, but 'rich for a day' is the stock payday gag
   and no purchase, amount, or place is ever named.
2. "Yesterday: rent, savings, dignity. Today: a receipt and a dream."
   Clean rhythm, but 'a receipt and a dream' is generic — any wallet in
   any broke joke could say it, so it fails the specificity test.
3. "You told me the $212 concert ticket was 'an investment in memories.'
   The memory is me being empty."
   Specific amount and a nice callback turn, but the wallet sounds like
   a narrator explaining the joke rather than confessing it.
4. "I survived payday with $6.40, two expired coupons, and the confidence
   of a man who said 'treat yourself' eleven times."
   The $6.40 and coupons are concrete; the ending trails into a count
   joke instead of landing one clean turn.
5. "Yesterday I had rent money and a savings plan; today I'm a $41.27
   DoorDash receipt for one burrito, a free-trial gym you'll never
   cancel, and lint."
   Before/after in one breath, an exact amount for an absurd single
   purchase, a broken promise (the free trial), and 'lint' as the final
   deflation. Relatable, specific, quotable on first read.
6. "Payday you promised we'd be 'responsible this month.' Responsible
   lasted until the shoe drop at 9:04am."
   The broken-promise angle is strong and the timestamp helps, but the
   shoe drop is niche and the wallet never says what it is left holding.
7. "I'm not empty, I'm just holding space for the overdraft fee, the
   parking ticket, and your ex's birthday gift."
   Good list energy, but three unrelated bills blur the single cause the
   brief asks for, and 'holding space' is a borrowed therapy gag.
8. "One day ago I could have bought groceries. Now I am a very expensive
   place to keep a library card."
   A tidy final image, yet nothing names what actually emptied it, so it
   reads as a generic broke joke with better manners.
"""

# Winner: candidate 5. It names the exact purchase that emptied the wallet
# ($41.27 of DoorDash for one burrito), the promise that will keep emptying
# it (the never-cancelled free-trial gym), and lands on 'lint' — the honest
# inventory of a wallet one day after payday.
import os

LINE = (
    "Yesterday I had rent money and a savings plan; today I'm a $41.27 "
    "DoorDash receipt for one burrito, a free-trial gym you'll never "
    "cancel, and lint."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
