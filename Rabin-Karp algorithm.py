#Implementation of Rabin Karp algorithm in Python
def rabin_karp(text, pattern, d=256, q=101):
    n, m = len(text), len(pattern)
    p_hash = 0  # Hash value for pattern
    t_hash = 0  # Hash value for text window
    h = 1       # Multiplier for the leftmost character
    result = []

    # Step 1: Compute h = (d^(m-1)) % q
    for i in range(m - 1):
        h = (h * d) % q

    # Step 2: Initial hash for pattern and first window of text
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # Step 3: Slide the pattern over the text
    for i in range(n - m + 1):
        # If hash values match, check characters one by one
        if p_hash == t_hash:
            if text[i:i + m] == pattern:
                result.append(i)

        # Compute hash for the next window
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q
            if t_hash < 0:
                t_hash += q

    return result


# Example usage
text = "GEEKS FOR GEEKS"
pattern = "GEEK"
print(rabin_karp(text, pattern))  # Output: [0, 10]
