# ArchiMate

[Pages](https://knuckles-team.github.io/archimate-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=archimate-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/archimate-mcp)](https://pypi.org/project/archimate-mcp/) [![License](https://img.shields.io/pypi/l/archimate-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/archimate-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/archimate-mcp/actions/workflows/connector.yml)

Read and edit an ArchiMate enterprise-architecture model: elements, relationships, views and folders, with import and export in the Open Exchange format.

## What you can ask

- List every application component in my architecture model.
- Which elements are directly connected to the Payments service, and by what relationships?
- Add a business process called Order Intake and place it on the Customer view.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="ArchiMate tools")`. Arbora serves this connector as the fleet server `archimate-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `archimate-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install archimate-mcp
archimate-mcp --transport stdio
```

## Example

Returns the elements of the loaded model; nothing in the model changes.

```python
act(
    op="fleet.call",
    params={
        "server": "archimate-mcp",
        "tool": "archimate_list_elements",
        "arguments": {},
    },
)
```

## Tools by purpose

34 tools; 16 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Model files | Create, load and save a model file and get a summary of what it holds. | `archimate_load`, `archimate_new_model`, `archimate_save` |
| Elements | List, search, read, add, change and delete elements, and look up the allowed element types. | `archimate_add_element`, `archimate_delete_element`, `archimate_update_element` |
| Relationships | List, read, add, change and delete relationships, check whether a type fits two elements and follow neighbours. | `archimate_add_relationship`, `archimate_delete_relationship`, `archimate_update_relationship` |
| Views | List and read views, create a view and place elements and connections on it. | `archimate_add_connection_to_view`, `archimate_add_element_to_view`, `archimate_create_view` |
| Folders | List folders, add a folder and move an element into one. | `archimate_add_folder`, `archimate_move_to_folder` |
| Open Exchange | Import a model from, or export it to, an Open Exchange file, or read the current model as one exchange document. | `archimate_export_open_exchange`, `archimate_import_open_exchange` |
| Knowledge graph | Load the current model into the knowledge graph as typed nodes. | `archimate_ingest_model`, `archimate_ingest_to_kg` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `ARCHI_MODEL_PATH` | no | The model file to load (default ./model.archimate). |
| `ARCHI_KG_INGEST` | no | On by default; set to 0 to stop the automatic knowledge-graph load when a model is opened. |
| `ARCHIMATE_ENABLE_EXCHANGE_IMPORT` | no | Allow an approved Open Exchange document to replace the model file. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
