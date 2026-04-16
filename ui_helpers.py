"""
ui_helpers.py — All rendering functions for the AI Classifier Lab.
"""

import streamlit as st


# ── CSS ────────────────────────────────────────────────────────────────────────
def render_css():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
    background: #F7F9FC;
}
.main > div { padding-top: 0.5rem; }
#MainMenu, footer { visibility: hidden; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0F1B2D !important;
}
[data-testid="stSidebar"] * {
    color: #C8D8F0 !important;
}
[data-testid="stSidebar"] .stButton > button {
    background: #1A2D4A !important;
    border: 1px solid #2A4A7A !important;
    color: #C8D8F0 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    text-align: left !important;
    padding: 0.5rem 0.8rem !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #1A56A0 !important;
    border-color: #4A90D9 !important;
    color: #FFFFFF !important;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1.05rem !important;
    border-radius: 12px !important;
    min-height: 52px !important;
    transition: all 0.15s ease !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1A56A0, #4A90D9) !important;
    color: white !important;
    border: none !important;
    font-size: 1.15rem !important;
    min-height: 58px !important;
    box-shadow: 0 4px 16px rgba(26,86,160,0.35) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(26,86,160,0.45) !important;
}

/* ── Cards ── */
.clf-card {
    background: white;
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.07);
    margin-bottom: 1.2rem;
    border-left: 5px solid;
}
.step-badge {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: white;
    background: #1A56A0;
    border-radius: 20px;
    padding: 3px 12px;
    display: inline-block;
    margin-bottom: 0.5rem;
}
.rule-box {
    background: #F0F4FF;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.95rem;
    line-height: 1.8;
    border: 1.5px solid #BDD7EE;
    white-space: pre-line;
}
.decision-box {
    border-radius: 20px;
    padding: 2rem 1.8rem;
    text-align: center;
    border: 3px solid;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}
.decision-emoji { font-size: 4rem; }
.decision-label {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.8rem;
    font-weight: 700;
    margin: 0.5rem 0 0.3rem;
}
.decision-explain {
    font-size: 0.95rem;
    line-height: 1.6;
    color: #444;
    text-align: left;
    margin-top: 1rem;
    background: white;
    border-radius: 10px;
    padding: 0.8rem 1rem;
}
.change-box {
    background: #FFFBEA;
    border: 2px solid #F9A825;
    border-radius: 14px;
    padding: 1rem 1.2rem;
    margin-top: 1rem;
}
.bias-box {
    background: #FFF3E0;
    border: 2px solid #FB8C00;
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
}
.discussion-q {
    background: white;
    border-radius: 12px;
    padding: 0.9rem 1.1rem;
    margin-bottom: 0.6rem;
    border-left: 4px solid #1A56A0;
    font-weight: 700;
    font-size: 1rem;
}
.progress-step {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.3rem 0.9rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 700;
    margin-right: 0.4rem;
}

/* ── Selects & sliders ── */
[data-testid="stSelectbox"] label,
[data-testid="stSlider"] label {
    font-weight: 800 !important;
    font-size: 1rem !important;
    color: #1A1A1A !important;
}
[data-testid="stSlider"] { margin-bottom: 0.4rem; }

/* ── Example student card ── */
.ex-card {
    background: #F7F9FC;
    border: 1.5px solid #E0E8F0;
    border-radius: 12px;
    padding: 0.8rem 1rem;
    margin-bottom: 0.6rem;
    font-size: 0.9rem;
}
.ex-name { font-weight: 800; color: #1A56A0; }
.ex-note { color: #555; font-style: italic; margin-top: 2px; }

/* ── Tablet touch targets ── */
select, [role="listbox"] { font-size: 1.1rem !important; }
</style>
""", unsafe_allow_html=True)


# ── Header ─────────────────────────────────────────────────────────────────────
def render_header(clf: dict):
    color  = clf["color"]
    light  = clf["light"]
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #{color}15, #{color}08);
            border: 2px solid #{color}40;
            border-radius: 18px;
            padding: 1.2rem 1.8rem;
            margin-bottom: 0.8rem;
            display: flex;
            align-items: center;
            gap: 1rem;
        ">
            <span style="font-size:3rem;">{clf['emoji']}</span>
            <div>
                <div style="
                    font-family:'Space Grotesk',sans-serif;
                    font-size:1.7rem;
                    font-weight:700;
                    color:#{color};
                    line-height:1.2;
                ">{clf['name']}</div>
                <div style="font-size:0.95rem;color:#555;margin-top:0.2rem;">
                    {clf['description']}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ── Progress bar ───────────────────────────────────────────────────────────────
def render_progress(stage: int):
    steps = [
        (1, "Choose Classifier"),
        (2, "Read the Rule"),
        (3, "Run a Test"),
        (4, "Change Something"),
        (5, "Discuss"),
    ]
    html = ""
    for s, label in steps:
        if s < stage:
            bg, fg = "#06D6A0", "white"
            icon = "✅"
        elif s == stage:
            bg, fg = "#1A56A0", "white"
            icon = "▶"
        else:
            bg, fg = "#E8EEF5", "#888"
            icon = str(s)
        html += (
            f'<span class="progress-step" style="background:{bg};color:{fg};">'
            f'{icon} {label}</span>'
        )
    st.markdown(f'<div style="margin-bottom:0.3rem;">{html}</div>', unsafe_allow_html=True)


# ── Rule card ──────────────────────────────────────────────────────────────────
def render_rule_card(clf: dict, step: int = 2):
    color = clf["color"]
    st.markdown(
        f'<div class="step-badge" style="background:#{color};">Step {step} — Read the Rule</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="clf-card" style="border-color:#{color};">
            <div style="font-family:'Space Grotesk',sans-serif;font-weight:700;
                        font-size:1.1rem;color:#{color};margin-bottom:0.6rem;">
                {clf['rule_title']}
            </div>
            <div class="rule-box">{clf['rule_plain']}</div>
            <div style="font-size:0.82rem;color:#888;margin-top:0.6rem;font-style:italic;">
                💡 Read this rule aloud together before testing!
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Show hidden bias hint toggle
    with st.expander("🔍 Is there a hidden rule? (reveal after testing)"):
        st.warning(clf["hidden_bias"])


# ── Input form ─────────────────────────────────────────────────────────────────
def render_input_form(clf: dict, current_inputs: dict, step: int = 3) -> dict:
    color = clf["color"]
    st.markdown(
        f'<div class="step-badge" style="background:#{color};">Step {step} — Enter Your Test</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="clf-card" style="border-color:#{color};padding-bottom:0.5rem;">
            <div style="font-size:0.95rem;color:#555;margin-bottom:0.8rem;">
                Change any value below, then tap <strong>Run the AI!</strong>
            </div>
        """,
        unsafe_allow_html=True,
    )

    new_inputs = {}
    for f in clf["fields"]:
        key     = f["key"]
        label   = f"{f['icon']}  {f['label']}" if f["icon"] else f["label"]
        default = current_inputs.get(key, f["default"])

        if f["kind"] == "select":
            opts = f["options"]
            idx  = opts.index(default) if default in opts else 0
            new_inputs[key] = st.selectbox(label, opts, index=idx,
                                            key=f"inp_{clf['name']}_{key}")
        elif f["kind"] == "slider":
            new_inputs[key] = st.slider(
                label, min_value=f["min_v"], max_value=f["max_v"],
                step=f["step"], value=int(default),
                key=f"inp_{clf['name']}_{key}",
            )

        if f["hint"]:
            st.markdown(
                f'<div style="font-size:0.78rem;color:#999;margin:-0.4rem 0 0.4rem 0.2rem;">'
                f'ℹ️ {f["hint"]}</div>',
                unsafe_allow_html=True,
            )

    st.markdown("</div>", unsafe_allow_html=True)
    return new_inputs


# ── Decision output ────────────────────────────────────────────────────────────
def render_decision_output(clf: dict, result: dict, step: int = 3):
    label  = result["label"]
    output = clf["outputs"][label]

    st.markdown(
        f'<div class="step-badge" style="background:#{clf["color"]};">Step {step} — AI Decision</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="decision-box" style="
            background:{output['bg']};
            border-color:{output['color']};
        ">
            <div class="decision-emoji">{output['emoji']}</div>
            <div class="decision-label" style="color:{output['color']};">
                {output['label']}
            </div>
            <div class="decision-explain">
                {result['explain']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ── Change highlight ───────────────────────────────────────────────────────────
def render_change_highlight(prev_result: dict, curr_result: dict,
                             changed_fields: list, step: int = 4):
    prev_label = prev_result.get("label", "")
    curr_label = curr_result.get("label", "")
    changed    = prev_label != curr_label

    st.markdown(
        f'<div class="step-badge" style="background:#F9A825;color:#333;">Step {step} — Did It Change?</div>',
        unsafe_allow_html=True,
    )

    fields_str = ", ".join(f"**{f}**" for f in changed_fields) if changed_fields else "nothing"

    if changed:
        st.markdown(
            f"""
            <div class="change-box">
                <div style="font-size:1.4rem;font-weight:900;color:#E65100;">
                    ⚡ Yes! The decision changed!
                </div>
                <div style="margin-top:0.5rem;font-size:0.95rem;color:#555;">
                    You changed: {fields_str}<br>
                    <strong>Before:</strong> {prev_result.get('verdict','—')}<br>
                    <strong>After:</strong> {curr_result.get('verdict','—')}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="change-box" style="background:#F0FFF4;border-color:#43A047;">
                <div style="font-size:1.2rem;font-weight:800;color:#2E7D32;">
                    🔒 Same decision — it didn't change.
                </div>
                <div style="margin-top:0.4rem;font-size:0.95rem;color:#555;">
                    You changed: {fields_str}<br>
                    The AI still decided: <strong>{curr_result.get('verdict','—')}</strong><br>
                    Try changing a <em>different</em> input — can you find one that flips the decision?
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ── Discussion panel ───────────────────────────────────────────────────────────
def render_discussion(clf: dict, result: dict):
    color = clf["color"]
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #{color}18, #{color}08);
            border: 2px solid #{color}50;
            border-radius: 18px;
            padding: 1.4rem 1.8rem;
            margin-bottom: 1rem;
        ">
            <div style="font-family:'Space Grotesk',sans-serif;font-size:1.4rem;
                        font-weight:700;color:#{color};margin-bottom:0.3rem;">
                💬 Step 5 — Discuss Together
            </div>
            <div style="font-size:0.95rem;color:#555;">
                Was the AI fair? Read each question aloud and share your thoughts
                with a family nearby!
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Bias reveal
    st.markdown(
        f'<div class="bias-box"><strong>🚨 The Hidden Bias:</strong><br><br>{clf["bias_note"]}</div>',
        unsafe_allow_html=True,
    )

    # Discussion questions
    st.markdown("#### 🗣️ Talk About It")
    for i, q in enumerate(clf["fix_prompts"]):
        st.markdown(
            f'<div class="discussion-q"><span style="color:#1A56A0;">Q{i+1}.</span> {q}</div>',
            unsafe_allow_html=True,
        )

    # Example students — show in columns
    st.markdown("#### 🧑‍🤝‍🧑 Try These Example Students")
    st.caption("Enter these values in the form above and see what the AI decides for each person.")

    cols = st.columns(2, gap="medium")
    for i, ex in enumerate(clf.get("example_students", [])):
        attrs = {k: v for k, v in ex.items() if k not in ("name", "note")}
        attr_str = "  |  ".join(f"{k.replace('_',' ')}: **{v}**" for k, v in attrs.items())
        with cols[i % 2]:
            st.markdown(
                f"""
                <div class="ex-card">
                    <div class="ex-name">{ex['name']}</div>
                    <div style="font-size:0.82rem;color:#444;margin:3px 0;">{attr_str}</div>
                    <div class="ex-note">→ {ex['note']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Fix-it write-in
    st.markdown("#### ✏️ Fix It — Write Your Own Rule")
    st.text_area(
        "How would YOU rewrite the AI's rule to make it fairer? Type your idea here:",
        placeholder="Example: The rule should only consider the quality of the work, not the student's grade or home language…",
        height=100,
        key="fix_it_answer",
    )
    if st.session_state.get("fix_it_answer"):
        st.success("Great thinking! 🌟 Share your rule with the family next to you.")

    # Connection to real AI
    st.markdown("---")
    st.info(
        "🌍 **Real-World Connection:** AI systems like this one are used in real schools, "
        "hospitals, and workplaces — often without people knowing. "
        "Understanding how bias gets into AI rules is one of the most important skills "
        "of the 21st century. **You just learned it!**"
    )
