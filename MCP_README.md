# Healthcare FAQ MCP Server

MCP (Model Context Protocol) is an open standard that lets AI apps like Claude use outside tools and data.
This server uses it to let Claude search this project's healthcare FAQ.

```text
Claude  <-- stdin/stdout -->  mcp_server.py  -->  FAISS index  <--  build_index.py  <--  data/patient_faq.md
```

| Tool | What it does |
| --- | --- |
| `search_faq(query, k=3)` | Finds the closest passages, with source and score |
| `get_document(doc_id)` | Returns one full FAQ entry |
| `list_topics()` | Lists all entries, grouped by section |

The score is a FAISS distance, so **lower is better**.

## Setup

You need Python 3.11+. Run these from the project folder.

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python build_index.py
```

`build_index.py` downloads the embedding model the first time, then saves the
index in `.faiss_index/`. Run it again whenever you edit `data/patient_faq.md`,
then restart the server.

`requirements.txt` pins `mcp<2` because version 2 renamed `FastMCP` to `MCPServer`.

## Test with MCP Inspector

You need a recent Node.js (22, 24 or 26). With the virtual environment active:

```bash
npx @modelcontextprotocol/inspector python mcp_server.py
```

In the browser, switch the server on, open **Tools**, pick `search_faq`, type a
query and click **Execute Tool**. Also try an empty query to see the error message.

![MCP Inspector running search_faq](images/mcp-inspector.png)

## Connect to Claude

Use **full paths**, because Claude starts the server from a different folder.
On Windows, the Python path is `C:\path\to\project\venv\Scripts\python.exe`.

### Claude Code

```bash
claude mcp add --scope user healthcare-faq -- /full/path/to/project/venv/bin/python /full/path/to/project/mcp_server.py
```

Check it with `claude mcp list`, or type `/mcp` inside Claude Code.

### Claude Desktop

Open **Settings > Developer > Edit Config** and add this to
`claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "healthcare-faq": {
      "command": "/full/path/to/project/venv/bin/python",
      "args": ["/full/path/to/project/mcp_server.py"]
    }
  }
}
```

On Windows, write each `\` as `\\` in this file. Then quit Claude Desktop fully
and open it again.

## Example conversation

From a real Claude Code session, shortened:

> **You:** What does my knowledge base say about missing a dose?
>
> *Claude calls `search_faq(query="What should I do if I miss a dose?")`*
>
> **Claude:** Your knowledge base has an entry on this (Medication section of
> `patient_faq.md`): "Follow the instructions on your medication leaflet or
> contact your doctor or pharmacist. Do not take a double dose unless a
> healthcare professional tells you to do so."

> **You:** What does my knowledge base say about flying to Mars?
>
> *Claude calls `search_faq(query="flying to Mars")` and `list_topics()`*
>
> **Claude:** Nothing. The knowledge base I have connected is a small healthcare
> FAQ, and it doesn't mention Mars or space travel.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `FAISS index not found` | Run `python build_index.py` |
| `No module named 'mcp'` or `'langchain_community'` | Use the Python inside `venv`, with its full path |
| First call is slow | Normal: the embedding model loads once, then it is fast |

This server gives general information only, not medical advice.
