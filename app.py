"""Interactive dashboard using the exported linear regression coefficients."""
import streamlit as st
from predict import MODEL, SPECS, score

st.set_page_config(page_title="EduPredict", page_icon="🎓", layout="wide")
st.html("""<style>
[data-testid="stMainBlockContainer"]{max-width:1260px;padding-top:3.1rem}
.title{background:linear-gradient(110deg,#4338bc,#783ce3,#6566ed);padding:2rem;border-radius:20px;margin-bottom:10px}
.title h1{font-size:clamp(1.55rem,3.5vw,2.2rem);padding:0 0 .65rem;color:white}
.title div{color:#f4f0ff;font-size:1.03rem}
.gauge{margin:1rem auto;display:grid;place-items:center;width:min(80%,211px);aspect-ratio:1;border-radius:100%}
.gauge div{background:#192539;text-align:center;border-radius:100%;display:flex;flex-direction:column;
width:86%;height:86%;justify-content:center;color:#c1cbe0}
.gauge strong{color:white;font-size:2.4rem}
</style>""")
with st.sidebar:
    st.title("🎓 EduPredict")
    st.caption("Student performance analytics")
    st.divider()
    st.subheader("Model information")
    st.write("Multiple linear regression")
    st.metric("Training records", f"{MODEL['train']:,}")
    st.metric("Testing records", f"{MODEL['test']:,}")
    st.metric("Mean absolute error", f"{MODEL['regression']['mae']:.2f} marks")
    st.divider()
    st.caption("Developed by Sanjay Bhukya")
st.html("""<div class="title"><h1>Student performance prediction</h1>
<div>Adjust the sliders to see how your estimated exam score changes.</div></div>""")
for col, (key, val) in zip(st.columns(3), [
    ("Student records", f"{MODEL['train']+MODEL['test']:,}"),
    ("Input features", len(SPECS)), ("Model status", "Active")]):
    with col.container(border=True):
        st.metric(key, val)
left, right = st.columns([1.18, 1], gap="large")
with left:
    st.subheader("Student details")
    values = [st.slider(label, lo, hi, default, key=f"input_{i}") for i, (label, lo, hi, default) in enumerate(SPECS)]
    def reset():
        for i, spec in enumerate(SPECS):
            st.session_state[f"input_{i}"] = spec[-1]
    st.button("Reset inputs", on_click=reset)
    with st.expander("View input summary"):
        for spec, value in zip(SPECS, values):
            st.write(f"{spec[0]} — {value}")
with right.container(border=True):
    st.subheader("Predicted exam score")
    result = score(values)
    st.html(f'<div class="gauge" style="background:conic-gradient(#ffc44f {result}%,#34435c 0)"><div><strong>{result:.2f}</strong>out of 100</div></div>')
    st.write(f"Change from previous score — {result-values[-1]:+.2f} marks")
    st.caption("An estimate for exploring patterns. Do not use it to grade students or make eligibility decisions.")
with st.expander("How does this model work?"):
    b, (h, a, p) = MODEL["intercept"], MODEL["weights"]
    st.write(f"Score = {b:.5f} + {h:.5f} × study hours + {a:.5f} × attendance (%) + {p:.5f} × previous score")
    st.write("The coefficients describe associations in the training data. Individual exam results can differ.")
