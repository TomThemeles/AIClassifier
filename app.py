import streamlit as st
import json
from classifiers import CLASSIFIERS, evaluate, get_changed_fields
from ui_helpers import (
    render_header, render_progress, render_rule_card,
    render_input_form, render_decision_output,
    render_change_highlight, render_discussion,
    render_css,
)

st.set_page_config(
    page_title="AI Classifier Lab",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

render_css()

# ── Session state ──────────────────────────────────────────────────────────
defaults = {
    "stage": 1,
    "classifier_key": list(CLASSIFIERS.keys())[0],
    "inputs": {},
    "prev_inputs": None,
    "result": None,
    "prev_result": None,
    "changed_fields": [],
    "show_discussion": False,
    "test_count": 0,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

clf = CLASSIFIERS[st.session_state.classifier_key]

# ── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🤖 AI Classifier Lab")
    st.markdown("---")

    st.markdown("### 📚 Choose a Classifier")
    for key, c in CLASSIFIERS.items():
        selected = key == st.session_state.classifier_key
        label = f"{'✅ ' if selected else ''}{c['emoji']}  {c['name']}"
        if st.button(label, key=f"clf_{key}", use_container_width=True):
            st.session_state.classifier_key = key
            st.session_state.inputs = {}
            st.session_state.prev_inputs = None
            st.session_state.result = None
            st.session_state.prev_result = None
            st.session_state.changed_fields = []
            st.session_state.stage = 1
            st.session_state.test_count = 0
            st.session_state.show_discussion = False
            st.rerun()

    st.markdown("---")
    st.markdown("### 🔢 Your Progress")
    tests = st.session_state.test_count
    st.markdown(f"**Tests run:** {tests}")
    if tests >= 1:
        st.success("✅ Step 3 done — you ran a test!")
    if tests >= 2:
        st.success("✅ Step 4 done — you changed something!")
    if st.session_state.show_discussion:
        st.success("✅ Step 5 — discussing!")

    st.markdown("---")
    st.markdown(
        "<p style='font-size:0.8rem;color:#aaa;'>STEAM Family Night<br>Grades 4–6 AI Activity</p>",
        unsafe_allow_html=True,
    )

# ── Main layout ────────────────────────────────────────────────────────────
clf = CLASSIFIERS[st.session_state.classifier_key]

render_header(clf)
render_progress(st.session_state.stage)

st.markdown("---")

col_left, col_right = st.columns([1, 1], gap="large")

# ─── LEFT: Rule + Input ───────────────────────────────────────────────────
with col_left:
    # Step 2 — show the rule
    render_rule_card(clf, step=2)

    st.markdown("<br>", unsafe_allow_html=True)

    # Step 3 — input form
    new_inputs = render_input_form(clf, st.session_state.inputs, step=3)

    run_col, disc_col = st.columns([1, 1], gap="medium")
    with run_col:
        if st.button("🚀  Run the AI!", use_container_width=True, type="primary"):
            prev = dict(st.session_state.inputs) if st.session_state.inputs else None
            prev_res = st.session_state.result
            result = evaluate(clf, new_inputs)

            st.session_state.prev_inputs  = prev
            st.session_state.prev_result  = prev_res
            st.session_state.inputs       = new_inputs
            st.session_state.result       = result
            st.session_state.test_count  += 1

            if prev is not None:
                st.session_state.changed_fields = get_changed_fields(prev, new_inputs)
            else:
                st.session_state.changed_fields = []

            if st.session_state.stage < 3:
                st.session_state.stage = 3 if st.session_state.test_count == 1 else 4
            elif st.session_state.test_count >= 2:
                st.session_state.stage = 4
            st.rerun()

    with disc_col:
        if st.session_state.result is not None:
            if st.button("💬  Discuss!", use_container_width=True):
                st.session_state.show_discussion = True
                st.session_state.stage = 5
                st.rerun()

# ─── RIGHT: Output ────────────────────────────────────────────────────────
with col_right:
    if st.session_state.result is None:
        st.markdown(
            """
            <div style="
                background:#F0F4FF;
                border:3px dashed #4A90D9;
                border-radius:20px;
                padding:3rem 2rem;
                text-align:center;
                margin-top:2rem;
            ">
                <div style="font-size:4rem;">🤖</div>
                <div style="font-size:1.4rem;font-weight:700;color:#4A90D9;margin-top:1rem;">
                    The AI is waiting…
                </div>
                <div style="font-size:1rem;color:#888;margin-top:0.5rem;">
                    Fill in the form and tap <strong>Run the AI!</strong> to see the decision.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        render_decision_output(clf, st.session_state.result, step=3)

        if st.session_state.changed_fields and st.session_state.prev_result is not None:
            render_change_highlight(
                st.session_state.prev_result,
                st.session_state.result,
                st.session_state.changed_fields,
                step=4,
            )

# ── Discussion (full width below) ─────────────────────────────────────────
if st.session_state.show_discussion and st.session_state.result is not None:
    st.markdown("---")
    render_discussion(clf, st.session_state.result)
