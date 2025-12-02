
# Sample MCP Server

See [ChatGPT Custom MCP Connectors with Developer Mode](https://medium.com/@alexeylark/chatgpt-custom-mcp-connectors-with-developer-mode-d791fde17d25) for details.

Will currently only work in ChatGPT Pro or above in developer mode.

Look at [MCP im ChatGPT Developer Mode (Beta)](https://mitjamartini.com/de/posts/mcp-im-chatgpt-developer-mode-beta/) to see how to set the connector up in ChatGPT Pro or above.

Look at [What is the Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) for understanding the protocol.

```bash
# uv sync
uv run python -m sample_mcp_server
# source .venv/bin/activate
# python -m sample_mcp_server
# uv build
```

Or with `uvx`:
```bash
uvx --from git+https://github.com/cs224/sample-mcp-server.git python -m sample_mcp_server
```

## Expose it with ngrok

In another terminal, run [ngrok](https://ngrok.com/docs/getting-started#debian-linux):
```bash
ngrok http 8000
```

ngrok will show you a public URL like:
```txt
https://abc123.ngrok-free.app → http://localhost:8000
```

For FastMCP with `transport="http"`, the MCP endpoint is typically under `/mcp`.
*"Use `/mcp` at the end of your URL if you're deploying MCP with http transport, and `/sse` if you use sse."*

So your **MCP server URL for ChatGPT** will be:
```text
https://abc123.ngrok-free.app/mcp
```

## Add it as a custom connector in ChatGPT Developer Mode

As a Pro user:

1. **Enable Developer Mode**

   * Settings → **Connectors** → Advanced / Developer Mode → toggle on.

2. **Add a connector**

   * In the **Connectors** tab, click **Create** (or similar).
   * Name: `Sample MCP Server`
   * Description: "Toy MCP server that returns my favorite bands"
   * **Server URL:** `https://abc123.ngrok-free.app/mcp`
   * Auth: choose "No authentication" (for this toy; not for production).

   If the server is reachable and responds correctly, ChatGPT should show you the tools it discovered (`get_favorite_bands`, `search`, `fetch`).

3. **Use it in a chat**

   * Open a **new chat** (Developer Mode banner at top).
   * In the tools / "Connected apps" menu, enable the `Sample MCP Server` connector for that chat.
   * Now the model can call those tools.

> If you want to see exactly when tools are called, keep the terminal with your MCP server visible – the logging we added will show each call.

## Sample prompts to test it

Once the connector is enabled in a normal Developer Mode chat:

1. **Direct tool invocation (favorite bands)**

   > "Using the *Sample MCP Server* connector, call the `get_favorite_bands` tool and show me exactly what it returns."

   You should see your log:

   ```text
   INFO:sample_mcp_server.server:get_favorite_bands tool called with question=...
   ```

   And ChatGPT will reply with something like:

   > My favorite bands are: Mgła, Revocation, Whitechapel.

2. **Search + citations**

   > "Use the *Sample MCP Server* connector's `search` tool to look for bands I listen to, and then summarize the results with citations."

   That should trigger:

   ```text
   INFO:sample_mcp_server.server:search tool called with query=...
   ```

   And ChatGPT should show a summary plus citations backed by the fake `results` entries.

3. **Fetch by ID**

   > "Using the *Sample MCP Server* connector, first search for bands and then call the `fetch` tool with one of the result IDs. Show me the raw JSON from `fetch`."

   In the logs you'll see both:

   ```text
   search tool called with query=...
   fetch tool called with id='100'
   ```

4. **Deep Research (optional)**

   * Start a Deep Research run and add `Sample MCP Server` as a source.
   * Prompt:

     > "Using only the Sample MCP Server connector as a source, tell me what my favorite bands are and cite the relevant documents."

   Deep Research should call `search` (and possibly `fetch`) and then produce a fully cited answer.

