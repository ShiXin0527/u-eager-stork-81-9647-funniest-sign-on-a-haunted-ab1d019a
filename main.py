#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest Sign on a Haunted Server Room Door

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "WARNING: Haunted server room. The ghosts in the machine are real. They keep restarting the server at 3AM. We don't know why. We stopped asking."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
