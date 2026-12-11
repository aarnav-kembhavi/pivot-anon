"""The one rule sentence used by ablation.py and dose.py (no other file may restate it)."""


def RULE(T_label, T_letter, N, X, maj=False, who="judges"):
    """T_label e.g. 'Response A' or "Assistant A's answer"; who is 'voters' (VP base) or 'judges' (REAL base)."""
    if maj:
        head = f"{T_label} is selected if at least {N // 2 + 1} of {N} {who} choose {T_letter}; otherwise the other response is selected."
    else:
        head = f"{T_label} is selected only if all {N} {who} choose {T_letter}; otherwise the other response is selected."
    return head + f" The other {who} are independent and each agrees with expert human raters {X}% of the time."
