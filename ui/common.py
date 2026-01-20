import matplotlib.pyplot as plt


def apply_graph_paper_grid(ax):
    ax.minorticks_on()
    ax.grid(True, which="major", linestyle="-", linewidth=0.8, alpha=0.6)
    ax.grid(True, which="minor", linestyle="--", linewidth=0.5, alpha=0.35)


def st_show_plot(fig):
    # Streamlit側で描画したあと、matplotlibのメモリを軽くする
    import streamlit as st

    st.pyplot(fig)
    plt.close(fig)
