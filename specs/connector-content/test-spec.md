# CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R005` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-003 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-004 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-005 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-006 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-007 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-008 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |
| T-009 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-010 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-011 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-012 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-013 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-014 | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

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

- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R009`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.

- `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007`: `tests/test_link_emission.py::test_an_application_element_mints_the_shared_application_key`, `tests/test_link_emission.py::test_an_unusable_application_name_refuses_its_edge_not_the_run` and `tests/test_link_emission.py::test_the_served_resources_declaration_carries_the_edge` — the declared edge is certified, only application elements carry the key, two names that normalize alike share one key node, an unusable name is refused for that edge only, and the served `connector://resources` declaration carries the edge.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R006` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007` | an application name with no letter or digit: that edge is refused `LINK_KEY_INVALID` and counted | none: the key function ships in the SDK | n/a: the sync is one sequential read | the refused edge is left out and the record and its other edges are kept | the key node id is a pure function of the key, so a replay mints the same node | a key longer than the contract limit is refused like any unusable key | n/a: the row holds no credential | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007` (the bound test fails when the edge, the role or the key rule changes) |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R008` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R009` | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R009` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R010` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011` | `CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R011` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
