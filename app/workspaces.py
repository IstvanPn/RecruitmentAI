
import streamlit as st


def render_workspaces(config):
    st.title("Departments & Workspaces")

    departments = config["departments"]

    st.subheader("Career & Income")

    career = departments.get("career_income", {})

    for workflow in career.get("workflows", []):
        with st.container(border=True):
            st.markdown(f"**{workflow['name']}**")
            st.caption(
                f"Discovery method: {workflow['discovery_method']}"
            )
            st.caption(
                f"Destination: {workflow['destination']}"
            )

            if workflow.get("reporting"):
                st.write(workflow["reporting"])

    st.divider()

    st.subheader("Venture Lab")

    venture = departments.get("venture_lab", {})

    for workflow in venture.get("workflows", []):
        with st.container(border=True):
            st.markdown(f"**{workflow['name']}**")
            st.caption(
                f"Activation: {workflow.get('activation', 'Not specified')}"
            )

    st.divider()

    st.subheader("Scheduling Configuration")

    scheduling = config["scheduling"]

    st.warning(
        "Python scheduling has not yet been activated. "
        "Historical ChatGPT schedules will not be "
        "automatically imported."
    )

    for workflow in scheduling.get(
        "workflows_requiring_independent_configuration", []
    ):
        st.write(f"• {workflow}")

    st.caption(
        "No unapproved times or frequencies are configured."
    )

    st.divider()

    st.subheader("Recruitment Decision Rules")

    rules = config["recruitment_rules"]

    st.write(
        "**Decision authority:**",
        rules.get("decision_authority", "Not specified")
    )

    st.write(
        "**Decision labels:**",
        ", ".join(rules.get("decision_labels", []))
    )

    for step in rules.get("application_workflow", []):
        st.write(f"• {step}")
