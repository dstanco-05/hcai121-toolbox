import streamlit as st
from toolbox.davidblackjack import BlackjackGame, hand_value

st.title("Blackjack")
st.caption("by David")

# Keep the game object in st.session_state so scores persist across rounds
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

# --- Player's Hand ---
st.subheader("Your Hand")
st.write("; ".join(game.player_hand) + f"  **(Total: {hand_value(game.player_hand)})**")

# --- Action Buttons (Hit / Stand) ---
if not game.over:
    btn1, btn2 = st.columns(2)
    with btn1:
        if st.button("Hit"):
            game.hit()
            st.rerun()
    with btn2:
        if st.button("Stand"):
            game.stand()
            st.rerun()

# --- Game Over Banner ---
if game.over:
    if "You win" in game.result:
        st.success(game.result)
    elif "Tie" in game.result:
        st.info(game.result)
    else:
        st.error(game.result)

# --- Next Hand Button ---
if st.button("Next hand"):
    game.new_round()
    st.rerun()
