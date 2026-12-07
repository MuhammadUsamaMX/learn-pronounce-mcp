# Learn Pronounce MCP Server

A minimal [Model Context Protocol](https://modelcontextprotocol.io/) server that exposes English pronunciation data from [Learn Pronounce](https://learnpronounce.xyz) — a free tool that speaks any English word aloud in six English accents (American, British, Australian, Indian, Canadian and Irish), with IPA transcriptions and word stress. No account, no ads, no sign-up.

## Tools

| Tool | Description |
| --- | --- |
| `pronounce_word` | IPA transcription (US + UK) of a word, plus a link to hear it spoken |
| `tricky_words` | List of tricky English words with IPA and audio links |
| `pronounce_url` | Audio page URL for any English word on Learn Pronounce |

## Install

```bash
pip install "mcp[cli]"
```

## Run

```bash
python server.py
```

The server uses the stdio transport, so point your MCP client (e.g. Claude Desktop) at it:

```json
{
  "mcpServers": {
    "learn-pronounce": {
      "command": "python",
      "args": ["/path/to/learn-pronounce-mcp/server.py"]
    }
  }
}
```

## Example

```
pronounce_word("colonel")
→ colonel: US /ˈkɜːrnəl/ · UK /ˈkɜːnəl/. Hear it in 6 accents at https://learnpronounce.xyz/word/colonel
```

## Data

IPA transcriptions are verified against the live word pages on [learnpronounce.xyz](https://learnpronounce.xyz). Words not in the built-in list still resolve to their audio page, e.g. `https://learnpronounce.xyz/word/<word>`.

## License

MIT
