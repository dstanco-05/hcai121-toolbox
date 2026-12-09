from toolbox.davidblackjack import make_deck, hand_value, BlackjackGame


def test_make_deck_has_52_unique_cards():
    deck = make_deck()
    assert len(deck) == 52
    assert len(set(deck)) == 52


def test_hand_value_face_cards_and_aces():
    assert hand_value(["♠ K", "♦ 7"]) == 17
    assert hand_value(["♠ A", "♣ 9"]) == 20
    # Ace drops from 11 to 1 to avoid busting
    assert hand_value(["♠ A", "♣ 9", "♦ 5"]) == 15
    # Two Aces count as 11 + 1 = 12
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

    # Round 2: Regular win (20 vs 18) -> wins becomes 2, blackjacks stays 1
    game.new_round(deck=["♥ 8", "♣ 10", "♦ 10", "♠ 10"])
    game.stand()
    assert (game.wins, game.blackjacks, game.losses, game.ties) == (2, 1, 0, 0)

    # Round 3: Tie (18 vs 18)
    game.new_round(deck=["♥ 8", "♣ 10", "♦ 8", "♠ 10"])
    game.stand()
    assert (game.wins, game.blackjacks, game.losses, game.ties) == (2, 1, 0, 1)


def test_split_identical_hand():
    # Player gets ♠ 8, ♦ 8; Dealer gets ♣ 10, ♥ 8 (18)
    # After split: Hand 1 gets ♠ K (18 -> Tie), Hand 2 gets ♦ Q (18), hits ♣ 3 (21 -> Win)
    deck = ["♣ 3", "♦ Q", "♠ K", "♥ 8", "♣ 10", "♦ 8", "♠ 8"]
    game = BlackjackGame(deck=deck)
    assert game.can_split()

    game.split()
    assert game.is_split
    assert len(game.player_hands) == 2
    assert game.player_hands[0] == ["♠ 8", "♠ K"]
    assert game.player_hands[1] == ["♦ 8", "♦ Q"]

    # Stand on Hand 1 (18) -> moves to Hand 2
    game.stand()
    assert not game.over
    assert game.active_hand == 1

    # Hit on Hand 2 (18 + 3 = 21), then Stand -> finishes round
    game.hit()
    game.stand()
    assert game.over
    assert (game.wins, game.ties, game.losses) == (1, 1, 0)

    
def test_split_ten_and_face_card():
    # Player gets ♠ 10, ♦ K (both worth 10); Dealer gets ♣ 9, ♥ 8 (17)
    deck = ["♣ 2", "♦ 8", "♠ 9", "♥ 8", "♣ 9", "♦ K", "♠ 10"]
    game = BlackjackGame(deck=deck)
    assert game.can_split()

    game.split()
    assert game.is_split
    assert len(game.player_hands) == 2
