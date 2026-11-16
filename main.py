
import streamlit as st
from pathlib import Path
import yaml

# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).parent
CONFIG_DIR = BASE_DIR / "config"

st.set_page_config(
    page_title="AI Recruitment Company",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# LOAD COMPANY CONFIGURATION
# --------------------------------------------------

def load_config(filename):
    file_path = CONFIG_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


company = load_config("company.yaml")
agents_config = load_config("agents.yaml")
guardrails = load_config("guardrails.yaml")


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🎯 Recruitment AI")
st.sidebar.caption("Company Operating System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Agent Management",
        "Company Governance",
        "Recruitment Pipeline",
        "Interview Preparation",
        "Reports & Intelligence"
    ]
)

st.sidebar.divider()
st.sidebar.caption(
    f"Version {company['company']['version']}"
)
st.sidebar.caption("Development Environment")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.title("AI Recruitment Company")
    st.caption("Your recruitment operation, managed by AI.")

    st.success("Company configuration loaded successfully.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Registered Agents", len(agents_config["agents"]))

    with col2:
        active_agents = sum(
            1 for agent in agents_config["agents"]
            if agent["enabled"]
        )
        st.metric("Active Agents", active_agents)

    with col3:
        status = (
            "Enabled"
            if guardrails["management_assistant"]["enabled"]
            else "Disabled"
        )
        st.metric("Management Assistant", status)

    st.divider()

    st.subheader("Company Departments")

    for agent in agents_config["agents"]:
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])

            with col1:
                st.subheader(agent["name"])
                st.caption(agent["role"].replace("_", " ").title())

            with col2:
                st.write(
                    "🟢 Enabled"
                    if agent["enabled"]
                    else "⚪ Disabled"
                )

    st.info(
        "The recruitment agents are registered but their "
        "AI capabilities have not yet been connected."
    )


# --------------------------------------------------
# AGENT MANAGEMENT
# --------------------------------------------------

elif page == "Agent Management":

    st.title("Agent Management")
    st.caption("Manage your company's specialist departments.")

    for agent in agents_config["agents"]:
        with st.expander(agent["name"]):

            st.write("Agent ID:", agent["id"])
            st.write("Responsibility:", agent["role"])
            st.write("Reports to:", agent["reports_to"] or "Company Owner")

            st.write(
                "Status:",
                "Enabled" if agent["enabled"] else "Disabled"
            )

    st.info("Configuration editing will be introduced in a later phase.")


# --------------------------------------------------
# COMPANY GOVERNANCE
# --------------------------------------------------

elif page == "Company Governance":

    st.title("Company Governance")
    st.caption("Owner-controlled management permissions.")

    assistant = guardrails["management_assistant"]

    st.write(
        "Management Assistant:",
        "Enabled" if assistant["enabled"] else "Disabled"
    )

    st.subheader("Current permissions")

    for permission, allowed in assistant["permissions"].items():
        st.write(
            f"{'🟢' if allowed else '🔴'} "
            f"{permission.replace('_', ' ').title()}"
        )

    st.warning(
        "These settings are currently read-only. "
        "Interactive guardrail management will be added later."
    )


# --------------------------------------------------
# OTHER WORKSPACES
# --------------------------------------------------

else:

    st.title(page)

    st.info(
        "This workspace is reserved for the next development phase."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI Recruitment Company | Private Development Environment"
)
