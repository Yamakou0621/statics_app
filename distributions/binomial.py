import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from scipy.stats import binom

from ui.common import apply_graph_paper_grid, st_show_plot


def render():
    st.subheader("Binomial Distribution: Bin(n, p)")
    st.write("Move sliders to see how the PMF and probabilities change.")

    # --- Sidebar (Binomial only) ---
    st.sidebar.header("Binomial parameters")
    n = st.sidebar.slider("n (trials)", min_value=1, max_value=200, value=20, step=1)
    p = st.sidebar.slider("p (success prob)", min_value=0.0, max_value=1.0, value=0.50, step=0.01)

    st.sidebar.header("Probability interval")
    k1 = st.sidebar.slider("k1", min_value=0, max_value=n, value=5, step=1)
    k2 = st.sidebar.slider("k2", min_value=0, max_value=n, value=min(15, n), step=1)

    left_k = min(k1, k2)
    right_k = max(k1, k2)

    # --- Model ---
    dist = binom(n=n, p=p)
    ks = np.arange(0, n + 1)
    pmf = dist.pmf(ks)

    # P(left_k <= X <= right_k) for discrete (inclusive)
    prob = dist.cdf(right_k) - dist.cdf(left_k - 1)

    mean = dist.mean()
    var = dist.var()

    # --- Plot ---
    fig, ax = plt.subplots()
    ax.bar(ks, pmf)
    ax.set_title("Binomial PMF")
    ax.set_xlabel("k")
    ax.set_ylabel("probability")

    highlight = (ks >= left_k) & (ks <= right_k)
    ax.bar(ks[highlight], pmf[highlight], alpha=0.6)

    ax.set_xlim(-0.5, n + 0.5)
    ax.set_ylim(0.0, 1.05 * float(pmf.max() if pmf.size else 1.0))

    apply_graph_paper_grid(ax)
    st_show_plot(fig)

    # --- Numbers ---
    st.subheader("Results")
    st.write(f"Interval: [{left_k}, {right_k}]")
    st.write(f"P({left_k} <= X <= {right_k}) = {prob:.6f}")

    st.subheader("Moments")
    col1, col2 = st.columns(2)
    col1.metric("Mean", f"{mean:.4f}")
    col2.metric("Variance", f"{var:.4f}")
