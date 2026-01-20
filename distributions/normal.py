import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from scipy.stats import norm

from ui.common import apply_graph_paper_grid, st_show_plot


def render():
    st.subheader("Normal Distribution: N(mu, sigma)")
    st.write("Move sliders to see how the curve and probabilities change.")

    # --- Sidebar (Normal only) ---
    st.sidebar.header("Normal parameters")
    mu = st.sidebar.slider("mu (mean)", min_value=-5.0, max_value=5.0, value=0.0, step=0.1)
    sigma = st.sidebar.slider(
        "sigma (std dev)", min_value=0.1, max_value=5.0, value=1.0, step=0.1
    )

    st.sidebar.header("Probability interval")
    a = st.sidebar.slider("a", min_value=-10.0, max_value=10.0, value=-1.0, step=0.1)
    b = st.sidebar.slider("b", min_value=-10.0, max_value=10.0, value=1.0, step=0.1)

    left = min(a, b)
    right = max(a, b)

    # --- Model ---
    dist = norm(loc=mu, scale=sigma)

    # X axis: centered at 0 and symmetric [-L, L]
    L = max(5.0, abs(mu) + 4.0 * sigma)
    x = np.linspace(-L, L, 800)
    pdf = dist.pdf(x)

    prob = dist.cdf(right) - dist.cdf(left)

    mean = dist.mean()
    var = dist.var()
    std = dist.std()

    # --- Plot ---
    fig, ax = plt.subplots()
    ax.plot(x, pdf)
    ax.set_title("Normal PDF")
    ax.set_xlabel("x")
    ax.set_ylabel("density")

    mask = (x >= left) & (x <= right)
    ax.fill_between(x[mask], pdf[mask], alpha=0.3)

    ax.set_xlim(-L, L)
    ax.set_ylim(0.0, 4.5)

    apply_graph_paper_grid(ax)
    st_show_plot(fig)

    # --- Numbers ---
    st.subheader("Results")
    st.write(f"Interval: [{left:.2f}, {right:.2f}]")
    st.write(f"P({left:.2f} <= X <= {right:.2f}) = {prob:.6f}")

    st.subheader("Moments")
    col1, col2, col3 = st.columns(3)
    col1.metric("Mean", f"{mean:.4f}")
    col2.metric("Variance", f"{var:.4f}")
    col3.metric("Std Dev", f"{std:.4f}")
