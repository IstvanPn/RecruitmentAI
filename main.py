
import streamlit as st

from app.config_loader import load_all_configs
from app.dashboard import render_dashboard
from app.agent_management import render_agent_management
from app.governance import render_governance
from app.workspaces import render_workspaces


# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Recruitment Company",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# LOAD COMPANY CONFIGURATION
# --------------------------------------------------

try:
    config = load_all_configs()

except Exception as error:
    st.error("Unable to load company configuration.")
    st.exception(error)
    st.stop()


# --------------------------------------------------
# SIDEBAR BRANDING
# --------------------------------------------------

st.sidebar.title("🎯 Recruitment AI")
st.sidebar.caption("Company Operating System")
st.sidebar.divider()


# --------------------------------------------------
# PAGE DEFINITIONS
# --------------------------------------------------

dashboard = st.Page(
    lambda: render_dashboard(config),
    title="Dashboard",
    icon=":material/dashboard:",
    url_path="dashboard",
    default=True
)

agents = st.Page(
    lambda: render_agent_management(config),
    title="Agent Management",
    icon=":material/smart_toy:",
    url_path="agent-management"
)

governance = st.Page(
    lambda: render_governance(config),
    title="Company Governance",
    icon=":material/security:",
    url_path="governance"
)

workspaces = st.Page(
    lambda: render_workspaces(config),
    title="Departments & Workspaces",
    icon=":material/account_tree:",
    url_path="workspaces"
)


# --------------------------------------------------
# APPLICATION NAVIGATION
# --------------------------------------------------

pages = {
    "Company": [
        dashboard,
        agents,
        governance,
        workspaces
    ]
}

page = st.navigation(pages)


# --------------------------------------------------
# SIDEBAR FOOTER
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.caption(
    f"Architecture v{config['company']['metadata']['architecture_version']}"
)

st.sidebar.caption("Private Development Environment")


# --------------------------------------------------
# RUN SELECTED PAGE
# --------------------------------------------------

page.run()
