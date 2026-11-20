
import streamlit as st
import yaml

from pathlib import Path

# ==================================================
# APPLICATION CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
CONFIG_DIR = BASE_DIR / "config"
DOCS_DIR = BASE_DIR / "docs"

st.set_page_config(
    page_title="AI Recruitment Company",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CONFIGURATION LOADER
# ==================================================

@st.cache_data
def load_config(filename):
    path = CONFIG_DIR / filename

    with open(path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def load_document(filename):
    path = DOCS_DIR / filename

    if not path.exists():
        return None

    return path.read_text(encoding="utf-8")


try:
    company = load_config("company.yaml")
    agents_config = load_config("agents.yaml")
    guardrails = load_config("guardrails.yaml")
    departments = load_config("departments.yaml")
    recruitment_rules = load_config("recruitment_rules.yaml")
    scheduling = load_config("scheduling.yaml")

    agents = agents_config["agents"]
    metadata = company["metadata"]

except Exception as error:
    st.error(f"Application configuration error: {error}")
    st.stop()


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("🎯 AI Recruitment Company")
st.sidebar.caption("Company Operating System")

pages = [
    "Dashboard",
    "Agent Management",
    "Company Architecture",
    "Company Governance",
    "Recruitment Operations",
    "Venture Lab",
    "Scheduling",
    "Documentation"
]

page = st.sidebar.radio("Navigation", pages)

st.sidebar.divider()

st.sidebar.caption(
    f"Architecture v{metadata.get('architecture_version', 'Unknown')}"
)

st.sidebar.caption("Private Development Environment")


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.title("AI Recruitment Company")

    st.caption(
        "An intelligent recruitment operation "
        "powered by coordinated AI agents."
    )

    st.success("Company configuration loaded successfully.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Core Agents", len(agents))

    with col2:
        st.metric(
            "Operational Workstreams",
            len(company.get("operational_workstreams", []))
        )

    with col3:
        st.metric(
            "Architecture Version",
            metadata.get("architecture_version", "Unknown")
        )

    st.divider()

    st.subheader("Core Recruitment Team")

    columns = st.columns(3)

    for index, agent in enumerate(agents):

        with columns[index % 3]:

            with st.container(border=True):

                st.subheader(
                    f"{agent['number']}. {agent['name']}"
                )

                st.write(agent["primary_responsibility"])

                if agent.get("aliases"):
                    st.caption(
                        "Aliases: " +
                        ", ".join(agent["aliases"])
                    )

    st.divider()

    st.subheader("Operational Workstreams")

    for workstream in company.get(
        "operational_workstreams", []
    ):

        st.markdown(
            f"**{workstream['name']}**"
        )

        st.caption(
            ", ".join(workstream.get("workflows", []))
        )

    st.info(
        "The application foundation is connected to the "
        "approved configuration. AI execution and agent "
        "orchestration will be implemented in subsequent phases."
    )


# ==================================================
# AGENT MANAGEMENT
# ==================================================

elif page == "Agent Management":

    st.title("Agent Management")

    st.caption(
        "The six-agent operational recruitment structure."
    )

    for agent in agents:

        with st.expander(
            f"{agent['number']}. {agent['name']}",
            expanded=agent["number"] == 1
        ):

            st.write("Agent ID:", agent["id"])

            st.write(
                "Primary responsibility:",
                agent["primary_responsibility"]
            )

            st.write("Agent number:", agent["number"])

            if agent.get("aliases"):
                st.write(
                    "Operational aliases:",
                    ", ".join(agent["aliases"])
                )

    st.divider()

    st.info(
        "Agent instruction management, model configuration, "
        "permissions and execution controls will be connected "
        "through the Management Assistant."
    )


# ==================================================
# COMPANY ARCHITECTURE
# ==================================================

elif page == "Company Architecture":

    st.title("Company Architecture")

    st.subheader("Organisational authority")

    for layer in company.get("authority_layers", []):

        with st.container(border=True):

            st.markdown(f"### {layer['name']}")

            st.write(
                layer.get("component", layer.get("authority", ""))
            )

            for responsibility in layer.get(
                "responsibilities", []
            ):

                st.write(f"• {responsibility}")

    st.divider()

    st.subheader("Core Agent Structure")

    for agent in agents:

        st.write(
            f"**{agent['number']}. {agent['name']}** — "
            f"{agent['primary_responsibility']}"
        )

    st.divider()

    st.subheader("Architecture Status")

    st.write(
        "Architecture version:",
        metadata.get("architecture_version")
    )

    st.write(
        "Effective date:",
        metadata.get("effective_date")
    )

    st.write(
        "Status:",
        metadata.get("status")
    )


# ==================================================
# COMPANY GOVERNANCE
# ==================================================

elif page == "Company Governance":

    st.title("Company Governance")

    st.warning(
        "Governance settings are displayed as read-only. "
        "This interface does not grant or modify permissions."
    )

    st.subheader("Management Assistant")

    assistant = guardrails.get(
        "management_assistant", {}
    )

    st.write(
        "Separate owner-facing control plane:",
        assistant.get(
            "separate_owner_facing_control_plane", False
        )
    )

    st.subheader("Permitted responsibilities")

    for permission in assistant.get("may", []):

        st.write(f"🟢 {permission}")

    st.subheader("Protected restrictions")

    for restriction in assistant.get("must_not", []):

        st.write(f"🔴 {restriction}")

    st.divider()

    st.subheader("External Application Approval")

    approval = guardrails.get(
        "external_application_submission", {}
    )

    st.write(
        "Individual owner approval required:",
        approval.get("requires_individual_owner_approval")
    )

    st.write(
        "Approval scope:",
        approval.get("approval_scope")
    )

    st.write(
        "Blanket approval permitted:",
        approval.get("blanket_approval_permitted")
    )

    st.divider()

    st.subheader("Unresolved Governance Controls")

    for control in guardrails.get(
        "unresolved_controls", []
    ):

        st.write(f"• {control}")


# ==================================================
# RECRUITMENT OPERATIONS
# ==================================================

elif page == "Recruitment Operations":

    st.title("Recruitment Operations")

    st.subheader("Recruitment Decision Authority")

    st.write(
        "Final recruitment decisions:",
        recruitment_rules.get("decision_authority")
    )

    st.write(
        "Available decision labels:",
        ", ".join(
            recruitment_rules.get("decision_labels", [])
        )
    )

    st.divider()

    st.subheader("Application Workflow")

    for index, step in enumerate(
        recruitment_rules.get("application_workflow", []),
        start=1
    ):

        st.write(f"{index}. {step}")

    st.divider()

    st.subheader("Recruitment Departments")

    for workflow in departments.get(
        "career_income", {}
    ).get("workflows", []):

        with st.container(border=True):

            st.subheader(workflow["name"])

            st.write(
                "Discovery method:",
                workflow.get("discovery_method", "Not specified")
            )

            st.write(
                "Destination:",
                workflow.get("destination", "Not specified")
            )


# ==================================================
# VENTURE LAB
# ==================================================

elif page == "Venture Lab":

    st.title("Venture Lab")

    venture = departments.get("venture_lab", {})

    st.caption(
        "Separate business workstream, independent "
        "of recruitment operations."
    )

    for workflow in venture.get("workflows", []):

        with st.container(border=True):

            st.subheader(workflow["name"])

            st.write(
                "Activation:",
                workflow.get("activation", "Not specified")
            )

            if "traction_threshold" in workflow:

                st.write(
                    "Traction threshold:",
                    workflow["traction_threshold"]
                )

    st.info(
        "Venture Operations remains conditional. "
        "No activation threshold has been invented."
    )


# ==================================================
# SCHEDULING
# ==================================================

elif page == "Scheduling":

    st.title("Scheduling")

    st.warning(
        "No new Python schedules have been activated."
    )

    st.write(
        scheduling.get("status")
    )

    st.subheader("Workflows requiring configuration")

    for workflow in scheduling.get(
        "workflows_requiring_independent_configuration", []
    ):

        st.write(f"• {workflow}")

    st.divider()

    st.subheader("Historical Schedule References")

    for schedule in scheduling.get(
        "historical_schedule_references", []
    ):

        st.write(f"• {schedule}")

    st.info(
        "Historical ChatGPT schedules will not be "
        "automatically activated in this application."
    )


# ==================================================
# DOCUMENTATION
# ==================================================

elif page == "Documentation":

    st.title("Company Documentation")

    documents = sorted(DOCS_DIR.glob("*.md"))

    if not documents:

        st.info("No documentation files found.")

    else:

        document_names = [
            document.name for document in documents
        ]

        selected = st.selectbox(
            "Select a document",
            document_names
        )

        content = load_document(selected)

        if content and content.strip():

            st.markdown(content)

        else:

            st.warning(
                "This document is currently empty."
            )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "AI Recruitment Company | "
    "Private Development Environment | "
    "Architecture v1.1"
)
