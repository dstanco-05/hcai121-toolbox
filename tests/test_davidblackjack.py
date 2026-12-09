from toolbox.davidblackjack import make_deck, hand_value, BlackjackGame


def test_make_deck_has_52_unique_cards():
    deck = make_deck()
    assert len(deck) == 52
    assert len(set(deck)) == 52


def test_hand_value_face_cards_and_aces():
    assert hand_value(["♠ K", "♦ 7"]) == 17
    assert hand_value(["♠ A", "♣ 9"]) == 20
    # Ace should drop from 11 to 1 to avoid busting
    assert hand_value(["♠ A", "♣ 9", "♦ 5"]) == 15
    # Two Aces should count as 11 + 1 = 12
    assert hand_value(["♠ A", "♥ A"]) == 12


def test_player_busts_on_hit():
    # Player gets ♠ 10, ♦ 9 (19); Dealer gets ♣ 5, ♥ 6 (11); next hit is ♠ 8 -> 27 (Bust)
    deck = ["♠ 8", "♥ 6", "♣ 5", "♦ 9", "♠ 10"]
    game = BlackjackGame(deck=deck)
    assert not game.over

    game.hit()
    assert game.over
    assert game.result == "Bust! Dealer wins."
    assert game.losses == 1


def test_natural_blackjack_and_score_tracking():
    # Round 1: Player dealt natural Blackjack (♠ A, ♦ K) vs Dealer (♣ 10, ♥ 8)
    game = BlackjackGame(deck=["♥ 8", "♣ 10", "♦ K", "♠ A"])
    assert game.over
    assert game.result == "Blackjack! You win!"
    assert (game.wins, game.blackjacks, game.losses, game.ties) == (1, 1, 0, 0)

    # Round 2: Regular win (20 vs 18) -> wins increases to 2, blackjacks stays 1
    game.new_round(deck=["♥ 8", "♣ 10", "♦ 10", "♠ 10"])
    game.stand()
    assert (game.wins, game.blackjacks, game.losses, game.ties) == (2, 1, 0, 0)

    # Round 3: Tie (18 vs 18)
    game.new_round(deck=["♥ 8", "♣ 10", "♦ 8", "♠ 10"])
    game.stand()
    assert (game.wins, game.blackjacks, game.losses, game.ties) == (2, 1, 0, 1)
