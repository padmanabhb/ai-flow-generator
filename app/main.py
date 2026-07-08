import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.agents.orchestrator import generate_workflow

st.set_page_config(page_title='AI Flow Generator', page_icon=':compass:', layout='wide')

st.title('AI Flow Generator')
st.write('Enter your requirement and generate an interactive workflow output.')

requirement = st.text_area(
    'Requirement',
    placeholder='Example: Create a user signup flow with email verification and password reset.',
    height=180,
)

if st.button('Generate Workflow', type='primary'):
    if not requirement.strip():
        st.warning('Please enter a requirement first.')
    else:
        with st.spinner('Generating workflow...'):
            try:
                result = generate_workflow(requirement)

                st.subheader('Requirement (Structured)')
                st.code(result.get('requirement', ''), language='json')

                st.subheader('Flow')
                st.code(result.get('flow', ''), language='text')

                st.subheader('Mermaid Diagram')
                st.code(result.get('diagram', ''), language='mermaid')
            except Exception as ex:
                st.error(f'Failed to generate workflow: {ex}')
