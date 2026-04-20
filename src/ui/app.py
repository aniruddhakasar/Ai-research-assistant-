"""Streamlit web application for research assistant."""
import streamlit as st


def main():
    """Main Streamlit app."""
    st.set_page_config(
        page_title="AI Research Assistant",
        page_icon="🔬",
        layout="wide"
    )

    st.title("🔬 AI Research Assistant")
    st.markdown("""
    End-to-end intelligent research assistant with source citations and analytics.
    """)

    # TODO: Add tabs for:
    # - Chat interface
    # - Document management
    # - Analytics dashboard
    # - Settings

    with st.sidebar:
        st.header("Settings")
        st.write("Configuration options coming soon...")


if __name__ == "__main__":
    main()
