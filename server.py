"""Learn Pronounce MCP server.

A minimal, real MCP server that exposes English pronunciation data:
look up the IPA transcription of tricky English words and get a link
to hear each word spoken aloud in 6 accents on Learn Pronounce
(https://learnpronounce.xyz — free, no account).

Run with:  python server.py        (stdio transport, for Claude Desktop etc.)
Requires:  pip install -r requirements.txt   (mcp SDK v2; v1 also works)
"""

try:  # mcp SDK 2.x renamed FastMCP -> MCPServer
    from mcp.server.mcpserver import MCPServer
    mcp = MCPServer("learn-pronounce")
except ImportError:  # mcp SDK 1.x
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("learn-pronounce")

SITE = "https://learnpronounce.xyz"

# IPA verified against the live word pages on learnpronounce.xyz (2026-12-05).
# Each entry: word -> (US IPA, UK IPA). Where both accents share the same
# transcription, the two values are identical.
WORDS = {
    "colonel": ("/ˈkɜːrnəl/", "/ˈkɜːnəl/"),
    "quinoa": ("/ˈkiːnwɑː/", "/ˈkɪnwɑː/"),
    "epitome": ("/ɪˈpɪtəmi/", "/ɪˈpɪtəmi/"),
    "hyperbole": ("/haɪˈpɜːrbəli/", "/haɪˈpɜːbəli/"),
    "niche": ("/niːʃ/", "/niːʃ/"),
    "psychiatrist": ("/saɪˈkaɪətrɪst/", "/saɪˈkaɪətrɪst/"),
    "mischievous": ("/ˈmɪstʃɪvəs/", "/ˈmɪstʃɪvəs/"),
    "meme": ("/miːm/", "/miːm/"),
    "chauffeur": ("/ˈʃoʊfər/", "/ˈʃəʊfə/"),
    "gnocchi": ("/ˈnoʊki/", "/ˈnɒki/"),
}


@mcp.tool()
def pronounce_word(word: str) -> str:
    """Look up the IPA transcription of an English word and a link to hear it.

    Args:
        word: The English word to pronounce (e.g. "colonel").
    """
    key = word.strip().lower()
    entry = WORDS.get(key)
    audio = f"{SITE}/word/{key}"
    if entry is None:
        return (
            f'No built-in IPA entry for "{word}". '
            f"Hear it spoken in 6 accents at {audio} "
            f"or search any word at {SITE}."
        )
    us_ipa, uk_ipa = entry
    return (
        f"{key}: US {us_ipa} · UK {uk_ipa}. "
        f"Hear it in 6 accents (American, British, Australian, Indian, "
        f"Canadian, Irish) at {audio}."
    )


@mcp.tool()
def tricky_words() -> str:
    """List the tricky English words this server knows, with IPA and audio links."""
    lines = [
        f"- {w}: US {us} · UK {uk} — {SITE}/word/{w}"
        for w, (us, uk) in WORDS.items()
    ]
    return "Tricky English words (IPA verified on learnpronounce.xyz):\n" + "\n".join(lines)


@mcp.tool()
def pronounce_url(word: str) -> str:
    """Return the Learn Pronounce audio page URL for any English word.

    Args:
        word: The English word to hear pronounced.
    """
    key = word.strip().lower().replace(" ", "-")
    return f"{SITE}/word/{key}"


if __name__ == "__main__":
    mcp.run()
