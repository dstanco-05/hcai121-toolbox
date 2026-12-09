import streamlit as st
from toolbox.davidblackjack import BlackjackGame, hand_value

st.title("Blackjack")
st.caption("by David")

if "blackjack_game" not in st.session_state:
    st.session_state["blackjack_game"] = BlackjackGame()
game = st.session_state["blackjack_game"]

# --- Scoreboard ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Wins", game.wins)
col2.metric("Blackjacks", game.blackjacks)
col3.metric("Losses", game.losses)
col4.metric("Ties", game.ties)

st.divider()

# --- Dealer's Hand ---
st.subheader("Dealer's Hand")
if game.over:
    st.write("; ".join(game.dealer_hand) + f"  **(Total: {hand_value(game.dealer_hand)})**")
else:
    st.write(f"{game.dealer_hand[0]}; 🂠")

# --- Player's Hand(s) ---
if not game.is_split:
    st.subheader("Your Hand")
    st.write("; ".join(game.player_hand) + f"  **(Total: {hand_value(game.player_hand)})**")
else:
    st.subheader("Your Split Hands")
    for i, hand in enumerate(game.player_hands):
        active_tag = " 👈 *(Playing now)*" if (not game.over and i == game.active_hand) else ""
        st.write(f"**Hand {i + 1}:** " + "; ".join(hand) + f"  **(Total: {hand_value(hand)})**{active_tag}")

# --- Action Buttons (Hit / Stand / Split) ---
if not game.over:
    cols = st.columns(3 if game.can_split() else 2)
    with cols[0]:
        if st.button("Hit"):
            game.hit()
            st.rerun()
    with cols[1]:
        if st.button("Stand"):
            game.stand()
            st.rerun()
    if game.can_split():
        with cols[2]:
            if st.button("Split"):
                game.split()
                st.rerun()

# --- Game Over Banner ---
if game.over:
    if "You win" in game.result and "Dealer wins" not in game.result:
        st.success(game.result)
    elif "Tie" in game.result and "Dealer wins" not in game.result:
        st.info(game.result)
    elif "You win" in game.result:
        st.warning(game.result)
    else:
        st.error(game.result)

# --- Next Hand Button ---
if st.button("Next hand"):
    game.new_round()
    st.rerun()
