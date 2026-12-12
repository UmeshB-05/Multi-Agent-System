import streamlit as st
from pipeline import run_research_pipeline


st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)


def to_text(value):
    """Convert LangChain message objects and other results into displayable text."""
    if value is None:
        return ""
    if hasattr(value, "content"):
        return str(value.content)
    if isinstance(value, (dict, list, tuple)):
        return str(value)
    return str(value)


# ---------- Styling ----------
st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.35rem;
            font-weight: 750;
            margin-bottom: 0.15rem;
        }
        .subtitle {
            color: #8b929e;
            font-size: 1.02rem;
            margin-bottom: 1.5rem;
        }
        div[data-testid="stMetric"] {
            background: rgba(128, 128, 128, 0.08);
            border: 1px solid rgba(128, 128, 128, 0.18);
            padding: 14px;
            border-radius: 12px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Sidebar ----------
with st.sidebar:
    st.title("🔎 Research Studio")
    st.caption("Powered by your multi-agent LangChain pipeline")
    st.divider()
    st.markdown("### Pipeline")
    st.markdown(
        """
        1. **Search Agent** — finds relevant sources
        2. **Reader Agent** — extracts detailed content
        3. **Writer Chain** — drafts the report
        4. **Critic Chain** — reviews the report
        """
    )
    st.divider()
    st.caption("Your existing agents and pipeline remain in pipeline.py.")


# ---------- Main page ----------
st.markdown('<div class="main-title">Multi-Agent Research Assistant</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Enter a topic and let your research agents investigate, write, and review.</div>',
    unsafe_allow_html=True,
)

if "research_state" not in st.session_state:
    st.session_state.research_state = None
if "research_topic" not in st.session_state:
    st.session_state.research_topic = ""

with st.form("research_form"):
    topic = st.text_area(
        "Research topic",
        placeholder="Example: Recent advances in retrieval-augmented generation",
        height=100,
        help="Be specific for more focused search results and a better report.",
    )
    submitted = st.form_submit_button(
        "🚀 Start Research",
        type="primary",
        use_container_width=True,
    )

if submitted:
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        st.warning("Please enter a research topic before starting.")
    else:
        st.session_state.research_state = None
        st.session_state.research_topic = cleaned_topic

        try:
            with st.status("Research pipeline is running...", expanded=True) as status:
                st.write("🔍 Search Agent is finding relevant information...")
                st.write("📖 Reader Agent will scrape a relevant source...")
                st.write("✍️ Writer Chain will prepare the report...")
                st.write("🧐 Critic Chain will review the report...")

                result = run_research_pipeline(cleaned_topic)

                st.session_state.research_state = result
                status.update(
                    label="Research completed successfully!",
                    state="complete",
                    expanded=False,
                )
        except Exception as exc:
            st.error(f"Research failed: {exc}")
            st.exception(exc)


# ---------- Results ----------
result = st.session_state.research_state

if result:
    st.divider()
    st.subheader("Research results")
    st.caption(f"Topic: {st.session_state.research_topic}")

    search_text = to_text(result.get("search_results"))
    scraped_text = to_text(result.get("scraped_content"))
    report_text = to_text(result.get("report"))
    feedback_text = to_text(result.get("feedback"))

    metric_cols = st.columns(4)
    metric_labels = [
        ("Search", "Completed"),
        ("Reading", "Completed"),
        ("Writing", "Completed"),
        ("Review", "Completed"),
    ]
    for col, (label, value) in zip(metric_cols, metric_labels):
        col.metric(label, value)

    tab_search, tab_reader, tab_report, tab_critic = st.tabs(
        ["🔎 Search Results", "📚 Scraped Content", "📝 Final Report", "🧐 Critic Feedback"]
    )

    with tab_search:
        st.subheader("Search Agent Output")
        if search_text:
            st.markdown(search_text,unsafe_allow_html=False)
            st.download_button(
                "Download search results",
                data=search_text,
                file_name="search_results.txt",
                mime="text/plain",
            )
        else:
            st.info("The pipeline did not return search results.")

    with tab_reader:
        st.subheader("Reader Agent Output")
        if scraped_text:
            st.markdown(scraped_text)
            st.download_button(
                "Download scraped content",
                data=scraped_text,
                file_name="scraped_content.txt",
                mime="text/plain",
            )
        else:
            st.info("The pipeline did not return scraped content.")

    with tab_report:
        st.subheader("Final Research Report")
        if report_text:
            st.markdown(report_text)
            st.download_button(
                "⬇️ Download report",
                data=report_text,
                file_name="research_report.md",
                mime="text/markdown",
                type="primary",
            )
        else:
            st.info("The pipeline did not return a report.")

    with tab_critic:
        st.subheader("Critic Review")
        if feedback_text:
            st.markdown(feedback_text)
            st.download_button(
                "Download critic feedback",
                data=feedback_text,
                file_name="critic_feedback.txt",
                mime="text/plain",
            )
        else:
            st.info("The pipeline did not return critic feedback.")

elif not submitted:
    st.info("Your research output will appear here after you start a run.")
