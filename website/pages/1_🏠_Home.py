import streamlit as st
from utils.tournament_manager_postgres import get_active_tournament
st.set_page_config(
    page_title="Home",
    page_icon="🏠",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
from pathlib import Path

css_file = Path(__file__).parent.parent / "assets" / "styles.css"

with open(css_file) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    active_tournament = get_active_tournament()
# -----------------------------
# HERO
# -----------------------------

st.markdown("""
<div class="hero">

<h1>🏆</h1>

<h1>Nepal eFootball Hub</h1>

<h3>The Home of Competitive eFootball in Nepal</h3>

<p>
Welcome to the official platform of Nepal eFootball Hub.
Explore tournaments, fixtures, standings, knockout stages,
and championship history—all in one place.
</p>

</div>
""", unsafe_allow_html=True)

st.divider()


# -----------------------------
# Current Tournament
# -----------------------------

st.header("🔥 Current Tournament")

active_tournament = get_active_tournament()

with st.container(border=True):

    if active_tournament:

        st.markdown(f"## 🏆 {active_tournament['tournament_name']}")

        status = active_tournament["status"]

        if status == "Completed":
            status_icon = "🏆"
        elif status == "Group Stage Complete":
            status_icon = "✅"
        elif status == "Fixtures Generated":
            status_icon = "⚽"
        elif status == "Groups Drawn":
            status_icon = "🎲"
        elif status == "Teams Added":
            status_icon = "👥"
        else:
            status_icon = "🟢"

        st.markdown(f"**Status:** {status_icon} {status}")

        st.markdown(f"**Tournament Type:** {active_tournament['tournament_type']}")

        st.markdown(f"**Total Teams:** {active_tournament['total_teams']}")

        st.markdown("""
    Welcome to Nepal's premier eFootball tournament.

   Follow the tournament journey through the Group Stage,
Knockout Stage, and Grand Final.
""")

    else:

        st.info("No active tournament has been selected.")

st.divider()

# -----------------------------
# Latest Announcement
# -----------------------------

st.header("📢 Latest Announcement")

if active_tournament:

    st.success(
        f"🏆 **{active_tournament['tournament_name']}** is currently the active tournament."
    )

    st.info(f"""
**Tournament Status:** {active_tournament['status']}

Stay updated with fixtures, standings, qualified teams,
knockout matches, and tournament results.
""")

else:

    st.info("""
No tournament is currently active.

Please check back later for upcoming tournaments and announcements.
""")
# -----------------------------
# About
# -----------------------------

st.divider()

st.header("🇳🇵 About Nepal eFootball Hub")

st.markdown("""
Nepal eFootball Hub is a community-driven platform dedicated to promoting
competitive eFootball across Nepal.

Our mission is to organize fair, exciting, and professional tournaments
that bring together passionate players from all over the country.

Whether you're competing for the championship or following your favorite
players, Nepal eFootball Hub is your destination for fixtures, standings,
knockout stages, and tournament updates.
""")

# -----------------------------
# Meet Our Team
# -----------------------------

st.divider()

st.header("👥 Meet Our Team")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("assets/ananta.jpg", use_container_width=True)
    st.markdown("<h3 style='text-align:center;'>Ananta Silimbu</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:gray;'><b>Founder & Developer</b></p>", unsafe_allow_html=True)

with col2:
    st.image("assets/sudip.jpg", use_container_width=True)
    st.markdown("<h3 style='text-align:center;'>Sudip Limbu</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:gray;'><b>Co-Founder</b></p>", unsafe_allow_html=True)

with col3:
    st.image("assets/pustam.jpg", use_container_width=True)
    st.markdown("<h3 style='text-align:center;'>Pustam Limbu</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:gray;'><b>Co-Founder</b></p>", unsafe_allow_html=True)