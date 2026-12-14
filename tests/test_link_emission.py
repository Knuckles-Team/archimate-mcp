"""Application elements anchor the process link (CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007)."""

from __future__ import annotations

import pytest
from link_sync_support import served_edges, sync_records
from scion_sdk.ingest import load_declaration
from scion_sdk.links import get_contract, normalize_key
from scion_sdk.links.contracts import declaration_problem

from archimate_mcp.api.archimate_model import Element

CONTRACT = "process-instance-link"


def _edge():
    source = load_declaration("archimate_mcp").source("archimate-elements")
    (edge,) = source.edges
    return source, edge


@pytest.mark.spec("CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007")
def test_the_element_source_declares_one_certified_anchor_edge() -> None:
    source, edge = _edge()
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT,
        "anchor",
        "hasLinkKey",
    )
    # The role and the class are the contract's; the derived core property
    # resolves once the engine core catalog declares it.
    assert (
        declaration_problem(CONTRACT, edge.role, source.record_type, edge.relationship)
        is None
    )


@pytest.mark.spec("CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007")
def test_only_application_elements_carry_the_application_key() -> None:
    component = Element(type="ApplicationComponent", name="Order Service")
    actor = Element(type="BusinessActor", name="Order Service")
    assert component.to_dict()["applicationKey"] == "app:Order Service"
    assert "applicationKey" not in actor.to_dict()


@pytest.mark.spec("CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007")
async def test_an_application_element_mints_the_shared_application_key() -> None:
    records = [
        {
            "id": "e-1",
            "type": "ApplicationComponent",
            "name": "Order  Service",
            "applicationKey": "app:Order  Service",
        },
        {
            "id": "e-2",
            "type": "ApplicationService",
            "name": "order-service!",
            "applicationKey": "app:order-service!",
        },
        {"id": "e-3", "type": "BusinessActor", "name": "Clerk"},
    ]
    report, entities, relationships = await sync_records(
        "archimate_mcp", "archimate-elements", records
    )
    assert report.state == "completed" and report.link_refusals == 0
    key = normalize_key(get_contract(CONTRACT), "app:Order Service")
    assert key == "app:order-service"
    node = f"linkkey:{CONTRACT}:{key}"
    assert {(r.source.id, r.relationship, r.target) for r in relationships} == {
        ("e-1", "hasLinkKey", node),
        ("e-2", "hasLinkKey", node),
    }
    (minted,) = [e for e in entities if e.node_type == "LinkKey"]
    assert minted.id == node
    assert minted.properties == {"contract": CONTRACT, "key": key}


@pytest.mark.spec("CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007")
async def test_an_unusable_application_name_refuses_its_edge_not_the_run() -> None:
    records = [
        {
            "id": "e-1",
            "type": "ApplicationComponent",
            "name": "***",
            "applicationKey": "app:***",
        },
        {
            "id": "e-2",
            "type": "ApplicationComponent",
            "name": "Billing",
            "applicationKey": "app:Billing",
        },
    ]
    report, _entities, relationships = await sync_records(
        "archimate_mcp", "archimate-elements", records
    )
    assert report.state == "completed" and report.submitted == 2
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code, sample.contract) == (
        "e-1",
        "LINK_KEY_INVALID",
        CONTRACT,
    )
    assert [r.source.id for r in relationships] == ["e-2"]


@pytest.mark.spec("CONN-ARCHIMATE-MCP-CONNECTOR-CONTENT-R007")
async def test_the_served_resources_declaration_carries_the_edge() -> None:
    (edge,) = await served_edges("archimate_mcp", "archimate-elements")
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT,
        "anchor",
        "hasLinkKey",
    )
