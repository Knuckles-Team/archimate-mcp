# CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R005` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-003 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `archimate-architecture-analyst` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R009` | `tests/test_agent_rows.py` | The prompt `archimate-operator` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` | `tests/test_agent_rows.py` | The prompt `enterprise_architecture_specialist` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Rows awaiting bound tests
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: Each entity has a contract whose operation is the existing tool and whose recording validates against it.. Refusal: A contract naming a column absent from the ontology properties or a missing recording fails certification..
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R003`: planned proof `tests/test_access_contracts.py::test_exchange_document_contract_certified`. Expected: Rollup closes when `.1` to `.4` are verified. Root test: `tests/test_access_contracts.py::test_exchange_document_contract_certified`.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R003.1`: planned proof `tests/test_exchange_document_tool.py::test_read_returns_document_and_stable_revision`. Expected: Two reads of an unchanged model return the same revision.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R003.2`: planned proof `tests/test_access_contracts.py::test_exchange_document_contract_certified`. Expected: The contract names the tool and its columns.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R003.3`: planned proof `tests/test_access_contracts.py::test_exchange_recording_validates`. Expected: The recording validates against the contract.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R003.4`: planned proof `tests/test_ontology_rollup.py::test_element_classes_roll_up_to_engine_terms`. Expected: Every element class has one engine ancestor.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R004`: planned proof `tests/test_exchange_import_sink.py::test_released_document_replaces_model_once`. Expected: Rollup closes when `.1` to `.3` are verified. Root test: `tests/test_exchange_import_sink.py::test_released_document_replaces_model_once`.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R004.1`: planned proof `tests/test_exchange_import_sink.py::test_released_document_replaces_model_once`. Expected: A released document replaces the model once.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R004.2`: planned proof `tests/test_exchange_import_sink.py::test_stale_base_revision_refuses_and_keeps_model`. Expected: A stale base revision leaves the model file unchanged.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R004.3`: planned proof `tests/test_exchange_import_sink.py::test_registered_sink_round_trips_revision`. Expected: The read-back revision equals the released document digest.

## Row test entries

- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007`: `tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key`, `tests/test_link_emission.py::test_an_unusable_application_name_refuses_its_edge_not_the_run` and `tests/test_link_emission.py::test_the_served_resources_declaration_carries_the_edge` — the declared edge is certified, only application elements carry the key, two names that normalize alike share one key node, an unusable name is refused for that edge only, and the served `connector://resources` declaration carries the edge.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007` | an application name with no letter or digit: that edge is refused `LINK_KEY_INVALID` and counted | none: the key function ships in the SDK | n/a: the sync is one sequential read | the refused edge is left out and the record and its other edges are kept | the key node id is a pure function of the key, so a replay mints the same node | a key longer than the contract limit is refused like any unusable key | n/a: the row holds no credential | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007` (the bound test fails when the edge, the role or the key rule changes) |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R012` | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R012` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R012` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
