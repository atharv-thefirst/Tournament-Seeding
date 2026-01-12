import streamlit as st
import random

st.title("County Tournament Seeding Tool")

flight = st.selectbox(
    "Select Flight",
    ["Flight 1", "Flight 2", "Flight 3", "Flight 4", "Flight 5"]
)

players_text = st.text_area(
    "Enter Players / Doubles Teams (one per line)",
    height=200
)

players = [p.strip() for p in players_text.split("\n") if p.strip()]

if len(players) >= 8:
    st.subheader("Assign Top 8 Seeds")

    top_seeds = {}
    available_players = players.copy()

    for seed in range(1, 9):
        choice = st.selectbox(
            f"Seed {seed}",
            available_players,
            key=f"seed_{seed}"
        )
        top_seeds[seed] = choice

        if choice in available_players:
            available_players.remove(choice)

    if st.button("Generate Seeds 9–28"):
        remaining = available_players.copy()
        random.shuffle(remaining)

        final_seeds = []

        for seed in range(1, 9):
            final_seeds.append((seed, top_seeds[seed]))

        for i, player in enumerate(remaining):
            final_seeds.append((i + 9, player))

        st.subheader(f"Final Seeding – {flight}")

        for seed, player in final_seeds:
            st.write(f"Seed {seed}: {player}")

else:
    st.info("Enter at least 8 players to begin.")