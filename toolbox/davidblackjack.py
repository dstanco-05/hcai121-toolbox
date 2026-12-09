"""Blackjack game logic."""

import random

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


def make_deck():
    """Return a shuffled standard 52-card deck (suit first, e.g. '♠ A')."""
    deck = [f"{suit} {rank}" for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck


def hand_value(hand):
    """Calculate the best Blackjack value for a list of cards (e.g. ['♠ A', '♦ 10'])."""
    total = 0
    aces = 0
    for card in hand:
        rank = card.split()[1]  # Grabs the rank after the suit and space
        if rank in ("J", "Q", "K"):
            total += 10
        elif rank == "A":
            total += 11
            aces += 1
        else:
            total += int(rank)

    # Convert Aces from 11 to 1 if total exceeds 21
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total


class BlackjackGame:
    def __init__(self, deck=None):
        self.wins = 0
        self.blackjacks = 0
        self.losses = 0
        self.ties = 0
        self.new_round(deck)

    def new_round(self, deck=None):
        """Start a fresh hand while keeping the running scoreboard."""
        self.deck = list(deck) if deck is not None else make_deck()
        self.player_hand = [self.deck.pop(), self.deck.pop()]
        self.dealer_hand = [self.deck.pop(), self.deck.pop()]
        self.over = False
        self.result = ""

        # Check for immediate natural Blackjack (21 on first two cards)
        if hand_value(self.player_hand) == 21:
            self.over = True
            if hand_value(self.dealer_hand) == 21:
                self.ties += 1
                self.result = "Both have Blackjack! Push (Tie)!"
            else:
                self.wins += 1
                self.blackjacks += 1
                self.result = "Blackjack! You win!"

    def hit(self):
        """Deal one card to the player. Ends the round if the player busts."""
        if self.over:
            return
        self.player_hand.append(self.deck.pop())
        if hand_value(self.player_hand) > 21:
            self.over = True
            self.losses += 1
            self.result = "Bust! Dealer wins."

    def stand(self):
        """End player's turn, play out the dealer's hand, and decide the winner."""
        if self.over:
            return
        self.over = True

        # Dealer must hit until reaching at least 17
        while hand_value(self.dealer_hand) < 17:
            self.dealer_hand.append(self.deck.pop())

        player_score = hand_value(self.player_hand)
        dealer_score = hand_value(self.dealer_hand)

        if dealer_score > 21:
            self.wins += 1
            self.result = "Dealer busts! You win!"
        elif player_score > dealer_score:
            self.wins += 1
            self.result = "You win!"
        elif dealer_score > player_score:
            self.losses += 1
            self.result = "Dealer wins."
        else:
            self.ties += 1
            self.result = "Push (Tie)!"
