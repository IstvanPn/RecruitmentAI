
import streamlit as st


def render_dashboard(config):
    company = config["company"]
    agents = config["agents"]["agents"]
    departments = config["departments"]

    metadata = company.get("metadata", {})

    st.title("AI Recruitment Company")
    st.caption(
        "Your central recruitment and business operations platform."
    )

    st.success("Company configuration loaded successfully.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Core Agents", len(agents))

    with col2:
        st.metric(
            "Operational Workstreams",
            len(departments)
        )

    with col3:
        st.metric(
            "Architecture Version",
            metadata.get("architecture_version", "Not specified")
        )

    st.divider()

    st.subheader("Recruitment Agent Structure")

    for agent in sorted(agents, key=lambda item: item["number"]):
        with st.container(border=True):
            left, right = st.columns([4, 1])

            with left:
                st.markdown(
                    f"**{agent['number']}. {agent['name']}**"
                )
                st.caption(agent["primary_responsibility"])

            with right:
                st.caption("Registered")

    st.divider()

    st.subheader("Company Workstreams")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Career & Income")
        for workflow in departments.get(
            "career_income", {}
        ).get("workflows", []):
            st.write(f"• {workflow['name']}")

    with col2:
        st.markdown("### Venture Lab")
        for workflow in departments.get(
            "venture_lab", {}
        ).get("workflows", []):
            st.write(f"• {workflow['name']}")

    st.info(
        "Agent registration is established. "
        "AI execution, recruitment automation and integrations "
        "will be connected in subsequent implementation phases."
    )
