import streamlit as st
import pandas as pd
import plotly.express as px
from algorithms.genetic import genetic_algorithm
from algorithms.firefly import firefly_algorithm
from railway.timetable import build_timetable
from railway.constraints import evaluate_schedule
from simulation.experiments import repeated_experiments
from analysis.statistics import summarize

st.set_page_config(page_title="SmartRail | Scheduling Lab", page_icon="🚆", layout="wide")
st.title("🚆 SmartRail")
st.caption("Railway timetable optimization laboratory · Genetic Algorithm vs Firefly Algorithm")
st.warning("Educational simulation only. Uses illustrative services and simplified constraints—not live or official railway data.")

with st.sidebar:
    st.header("Experiment settings")
    population = st.slider("Population size", 10, 100, 40, 5)
    generations = st.slider("Generations", 10, 250, 100, 10)
    seed = st.number_input("Random seed", min_value=0, max_value=999999, value=7)
    runs = st.slider("Repeated runs", 5, 50, 20, 5)
    st.caption("Both algorithms share the same objective and timetable model.")

tabs = st.tabs(["Overview", "Live optimization", "Performance study", "About algorithms"])
with tabs[0]:
    st.subheader("Karwar → Madgaon demo corridor")
    stations = pd.DataFrame({"Station":["Karwar","Asnoti","Loliem","Canacona","Balli","Madgaon"],
                             "Distance (km)":[0,18,37,55,76,96], "Track":[0]*6})
    st.plotly_chart(px.line(stations, x="Distance (km)", y="Track", markers=True,
                            hover_name="Station", title="Illustrative single-track corridor"),
                    use_container_width=True)
    st.dataframe(stations, hide_index=True, use_container_width=True)
    st.info("The corridor is a simplified teaching model. Real railway dispatch requires certified operational systems and many additional constraints.")
with tabs[1]:
    if st.button("Run GA and Firefly optimization", type="primary"):
        with st.spinner("Optimizing timetable..."):
            ga = genetic_algorithm(population, generations, seed=int(seed))
            fa = firefly_algorithm(population, generations, seed=int(seed))
        st.session_state["results"] = {"Genetic Algorithm":ga, "Firefly Algorithm":fa}
    if "results" in st.session_state:
        results = st.session_state["results"]
        cols = st.columns(2)
        for col, name, result in zip(cols, results, results.values()):
            metrics = evaluate_schedule(result["solution"])
            with col:
                st.subheader(name)
                st.metric("Objective cost", f'{metrics["cost"]:.2f}')
                st.metric("Conflicts", metrics["conflicts"])
                st.metric("Total delay", f'{metrics["delay"]:.1f} min')
                st.dataframe(build_timetable(result["solution"]), use_container_width=True, hide_index=True)
                st.download_button(f"Download {name} timetable",
                    build_timetable(result["solution"]).to_csv(index=False),
                    file_name=name.lower().replace(" ","_")+"_timetable.csv", mime="text/csv")
        history = pd.DataFrame({"Generation":range(1,generations+1),
            "Genetic Algorithm":results["Genetic Algorithm"]["history"],
            "Firefly Algorithm":results["Firefly Algorithm"]["history"]})
        st.plotly_chart(px.line(history, x="Generation", y=["Genetic Algorithm","Firefly Algorithm"],
                                title="Convergence comparison"), use_container_width=True)
    else:
        st.write("Choose settings in the sidebar, then run both optimizers.")
with tabs[2]:
    st.write("Repeated independent runs help compare stability. These are newly computed results, not pre-recorded benchmark claims.")
    if st.button("Run repeated experiment"):
        with st.spinner("Running experiment batch..."):
            rows = repeated_experiments(runs, min(population,40), min(generations,100), int(seed))
            st.session_state["experiment_rows"] = rows
    if "experiment_rows" in st.session_state:
        df = pd.DataFrame(st.session_state["experiment_rows"])
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.plotly_chart(px.box(df, x="Algorithm", y="cost", points="all", title="Objective cost distribution"), use_container_width=True)
        values = {n:df[df.Algorithm==n]["cost"].tolist() for n in df.Algorithm.unique()}
        stats = summarize(values)
        st.json(stats)
        st.download_button("Download experiment CSV", df.to_csv(index=False), "smartrail_experiments.csv", "text/csv")
with tabs[3]:
    st.subheader("Genetic Algorithm (GA)")
    st.write("Maintains a population of candidate departure shifts. Tournament selection chooses parents; crossover combines them; mutation adds variation; elitism preserves the best candidates.")
    st.latex(r"\text{Fitness}(x)=\text{Delay}+0.5\,\text{Waiting}+10\,\text{Conflicts}+0.2\,\text{Completion}")
    st.subheader("Firefly Algorithm (FA)")
    st.write("Treats each candidate timetable as a firefly. Lower-cost solutions are brighter, and less bright solutions move toward brighter ones, with random movement for exploration.")
    st.latex(r"\beta(r)=\beta_0 e^{-\gamma r^2}")
    st.subheader("How to interpret")
    st.write("Lower objective cost is better under this demo's chosen weights. A single run is not proof that one algorithm is universally superior; compare repeated runs and report the settings and random seeds.")
