import streamlit as st
import time
import pandas as pd

from indexer import load_documents, create_inverted_index
from search import search_engine, rank_documents
from benchmark import run_benchmark


# PAGE CONFIGURATION
st.set_page_config(
    page_title="PySearch",
    page_icon="🔍",
    layout="wide"
)


# CUSTOM CSS
st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: white;
}

.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: #60A5FA;
    margin-top: 40px;
}

.subtitle {
    text-align: center;
    color: #94A3B8;
    font-size: 18px;
    margin-bottom: 35px;
}

div[data-testid="stTextInput"] {
    max-width: 750px;
    margin: auto;
}

div.stButton {
    text-align: center;
}

div.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    padding: 10px 35px;
    border: none;
}

.result-card {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    margin: 15px 0;
    border: 1px solid #334155;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">🔍 PySearch</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A Python-powered Local Text Search Engine</div>',
    unsafe_allow_html=True
)


# LOAD DOCUMENTS
@st.cache_data
def get_documents():

    return load_documents("dataset")


documents = get_documents()

index = create_inverted_index(documents)


# DOCUMENT STATISTICS
col1, col2 = st.columns(2)

with col1:
    st.metric("Indexed Documents", len(documents))

with col2:
    st.metric("Unique Search Terms", len(index))


st.divider()


# SEARCH INPUT
query = st.text_input(
    "Search",
    placeholder="Enter keywords to search..."
)

search_button = st.button("🔍 Search")


# SEARCH PROCESS
if search_button:

    if query.strip():

        start_time = time.perf_counter()

        results = search_engine(query, index, documents)

        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        scores = rank_documents(query, documents)

        benchmark_results = run_benchmark(
            query,
            documents,
            index
        )

        st.divider()

        # SEARCH SUMMARY
        st.subheader("Search Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Matching Documents", len(results))

        with col2:
            st.metric("Search Time", f"{execution_time:.4f} ms")


        # DISPLAY RESULTS
        if results:

            for filename in results:

                for document in documents:

                    if document["filename"] == filename:

                        st.markdown(
                            f"""
                            <div class="result-card">
                                <h3>📄 {filename}</h3>
                                <p>Relevance Score: {scores[filename]}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.write(document["content"])

        else:

            st.warning("No matching documents found.")


        # PERFORMANCE DASHBOARD
        st.divider()

        st.subheader("⚡ Algorithm Performance Comparison")

        benchmark_df = pd.DataFrame(
            list(benchmark_results.items()),
            columns=[
                "Algorithm",
                "Execution Time (ms)"
            ]
        )

        st.bar_chart(
            benchmark_df,
            x="Algorithm",
            y="Execution Time (ms)"
        )

        st.caption(
            "Note: The algorithms currently perform different search operations. "
            "Their execution times are not yet a controlled apples-to-apples comparison."
        )

        st.write("### Detailed Execution Times")

        for algorithm, execution_time in benchmark_results.items():

            st.write(
                f"**{algorithm}:** {execution_time:.6f} ms"
            )

    else:

        st.warning("Please enter a search query.")


# FOOTER
st.divider()

st.markdown(
    """
    <center style="color:#64748B">
        PySearch | Built with Python | Local Text Search Engine
    </center>
    """,
    unsafe_allow_html=True
)