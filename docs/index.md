# ArchiMate

Connects to ArchiMate models: list elements and relationships, build views, move items into folders, and export or import models.

**Ask your agent**

- Which elements are in the application layer of this model?
- Show me the views that already exist in this model.
- Which applications depend on the database element?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="ArchiMate tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install archimate-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `archimate_add_connection_to_view`, `archimate_add_element`, `archimate_add_element_to_view`, `archimate_add_folder`.

## Overview

`archimate-mcp` gives AI agents the full ArchiMate 3.x authoring surface through
typed, deterministic MCP tools. Archi has no native server API, so this package
ships its own dependency-light engine built on the Python standard library
(`xml.etree.ElementTree`). It provides:

- **`ArchiApi`** — a stateful façade over a single ArchiMate model file: model
  lifecycle, full CRUD on elements, relationships, folders, and views (diagrams),
  query/traversal, and Open Exchange Format import/export.
- **Six MCP tools** — `archi_model`, `archi_element`, `archi_relationship`,
  `archi_view`, `archi_folder`, and `archi_query`, spanning the complete ArchiMate
  vocabulary (Strategy, Business, Application, Technology, Physical, Motivation, and
  Implementation layers) with structural validation.

Models authored through `archimate-mcp` round-trip the Open Group Model Exchange
File Format, so they open directly in Archi and any conformant ArchiMate tool.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `ArchiApi` client, and the CLI entry points.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:ARCHI-*` registry.

</div>

## Quick start

```bash
pip install "archimate-mcp[mcp]"
archimate-mcp                       # stdio MCP server (default transport)
```

Point it at a working model file and run an HTTP server:

```bash
export ARCHI_MODEL_PATH=./model.archimate
archimate-mcp --transport http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
reverse proxy, and DNS).

## Spec delivery

[Spec delivery dashboard](spec-delivery/). No owned specs are recorded yet.
Missing requirement and code mappings remain unknown.
