import secrets
import string

"""
ALPHABET creates a pool that our shortcode is allowed to use 
it has roughly 250 k possibilities if we conclude the birthday paradox

"""
ALPHABET = string.ascii_letters + string.digits  # a-z, A-Z, 0-9 (62 chars)

"""
secrets module generates cryptographically strong random values.
 Unlike the standard random module—which is predictable if someone
   observes enough outputs—secrets uses your operating 
   system's secure randomness source
"""
def generate_short_code(length: int = 6) -> str:
    """Generate a cryptographically strong random short code."""
    return "".join(secrets.choice(ALPHABET) for _ in range(length))