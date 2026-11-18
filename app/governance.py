
import streamlit as st


def render_governance(config):
    st.title("Company Governance")

    st.caption(
        "Owner authority, management restrictions "
        "and application approval controls."
    )

    guardrails = config["guardrails"]

    st.subheader("Company Owner")

    st.success(
        "The Company Owner retains ultimate human authority."
    )

    assistant = guardrails.get("management_assistant", {})

    st.subheader("AI Management Assistant")

    st.write(
        "Separate owner-facing management control plane."
    )

    st.markdown("**Permitted responsibilities**")

    for permission in assistant.get("may", []):
        st.write(f"🟢 {permission}")

    st.markdown("**Protected restrictions**")

    for restriction in assistant.get("must_not", []):
        st.write(f"🔴 {restriction}")

    st.divider()

    st.subheader("Application Submission Governance")

    approval = guardrails.get(
        "external_application_submission", {}
    )

    if approval.get("requires_individual_owner_approval"):
        st.warning(
            "Every external application requires "
            "individual Company Owner approval."
        )

    st.write(
        "**Approval scope:**",
        approval.get("approval_scope", "Not specified")
    )

    st.write(
        "**Blanket approval permitted:**",
        "Yes" if approval.get(
            "blanket_approval_permitted", False
        ) else "No"
    )

    st.divider()

    st.subheader("Outstanding Governance Controls")

    for item in guardrails.get("unresolved_controls", []):
        st.write(f"• {item}")

    st.info(
        "This page is currently a read-only representation "
        "of approved governance requirements."
    )
