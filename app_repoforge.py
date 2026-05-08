import streamlit as st
st.title('RepoForge - GitHub Doc & Changelog Automator')
st.write('Input repo URL or mock data → auto-generate README/docs/changelog')
repo_url = st.text_input('Repo URL')
if st.button('Forge Docs'):
    st.success('Mock: Generated README + changelog! (Extend with GitHub API in prod)')
    st.download_button('Download README.md', 'Sample content here', 'README.md')