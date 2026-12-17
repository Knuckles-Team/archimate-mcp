"""What ArchiMate provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""


from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Read and edit an ArchiMate enterprise-architecture model: elements, relationships, "
        "views and folders, with import and export in the Open Exchange format."
    ),
    asks=(
        "List every application component in my architecture model.",
        "Which elements are directly connected to the Payments service, and by what relationships?",
        "Add a business process called Order Intake and place it on the Customer view.",
    ),
    example=ProfileExample(
        tool="archimate_list_elements",
        arguments={},
        text="Returns the elements of the loaded model; nothing in the model changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Model files",
            can_do="Create, load and save a model file and get a summary of what it holds.",
            tools=("archimate_new_model", "archimate_load", "archimate_save", "archimate_model_summary"),
        ),
        ProfilePurpose(
            purpose="Elements",
            can_do="List, search, read, add, change and delete elements, and look up the allowed element types.",
            tools=(
                "archimate_list_elements",
                "archimate_find_elements",
                "archimate_get_element",
                "archimate_add_element",
                "archimate_update_element",
                "archimate_delete_element",
                "archimate_elements_by_type",
                "archimate_element_types",
            ),
        ),
        ProfilePurpose(
            purpose="Relationships",
            can_do="List, read, add, change and delete relationships, check whether a type fits two elements and follow neighbours.",
            tools=(
                "archimate_list_relationships",
                "archimate_get_relationship",
                "archimate_add_relationship",
                "archimate_update_relationship",
                "archimate_delete_relationship",
                "archimate_relationship_types",
                "archimate_relationships_of",
                "archimate_neighbors",
                "archimate_validate_relationship",
            ),
        ),
        ProfilePurpose(
            purpose="Views",
            can_do="List and read views, create a view and place elements and connections on it.",
            tools=(
                "archimate_list_views",
                "archimate_get_view",
                "archimate_create_view",
                "archimate_add_element_to_view",
                "archimate_add_connection_to_view",
            ),
        ),
        ProfilePurpose(
            purpose="Folders",
            can_do="List folders, add a folder and move an element into one.",
            tools=("archimate_list_folders", "archimate_add_folder", "archimate_move_to_folder"),
        ),
        ProfilePurpose(
            purpose="Open Exchange",
            can_do="Import a model from, or export it to, an Open Exchange file, or read the current model as one exchange document.",
            tools=(
                "archimate_import_open_exchange",
                "archimate_export_open_exchange",
                "archimate_read_exchange_document",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the current model into the knowledge graph as typed nodes.",
            tools=("archimate_ingest_model", "archimate_ingest_to_kg"),
        ),
    ),
    settings=(
        ProfileSetting(
            name="ARCHI_MODEL_PATH",
            required=False,
            meaning="The model file to load (default ./model.archimate).",
            example="./model.archimate",
        ),
        ProfileSetting(
            name="ARCHI_KG_INGEST",
            required=False,
            meaning="On by default; set to 0 to stop the automatic knowledge-graph load when a model is opened.",
            example="1",
        ),
        ProfileSetting(
            name="ARCHIMATE_ENABLE_EXCHANGE_IMPORT",
            required=False,
            meaning="Allow an approved Open Exchange document to replace the model file.",
            example="1",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="ArchiMate",
    profile=PROFILE,
)
