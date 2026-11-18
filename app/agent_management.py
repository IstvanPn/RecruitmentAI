
import streamlit as st


def render_agent_management(config):
    st.title("Agent Management")
    st.caption(
        "Manage and inspect the six core recruitment agents."
    )

    agents = sorted(
        config["agents"]["agents"],
        key=lambda item: item["number"]
    )

    st.metric("Registered Core Agents", len(agents))

    for agent in agents:
        with st.expander(
            f"{agent['number']}. {agent['name']}"
        ):
            st.write("**Agent ID:**", agent["id"])
            st.write(
                "**Primary responsibility:**",
                agent["primary_responsibility"]
            )

            aliases = agent.get("aliases", [])

            st.write(
                "**Aliases:**",
                ", ".join(aliases) if aliases else "None"
            )

            if agent.get("instruction_source"):
                st.write(
                    "**Instruction source:**",
                    agent["instruction_source"]
                )

            if agent.get("instruction_status"):
                st.write(
                    "**Instruction status:**",
                    agent["instruction_status"]
                )

    st.divider()

    st.info(
        "Agent instruction editing, version control, "
        "testing and activation will be implemented "
        "through the Management Control Plane."
    )
