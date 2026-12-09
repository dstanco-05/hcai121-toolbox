"""Blackjack game logic with split support."""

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
        rank = card.split()[1]
        if rank in ("J", "Q", "K"):
            total += 10
        elif rank == "A":
            total += 11
            aces += 1
        else:
            total += int(rank)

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
        self.player_hands = [[self.deck.pop(), self.deck.pop()]]
        self.active_hand = 0
        self.is_split = False
        self.dealer_hand = [self.deck.pop(), self.deck.pop()]
        self.over = False
        self.result = ""

        # Check for immediate natural Blackjack (21 on first two cards)
        if hand_value(self.player_hands[0]) == 21:
            self.over = True
            if hand_value(self.dealer_hand) == 21:
                self.ties += 1
                self.result = "Both have Blackjack! Push (Tie)!"
            else:
                self.wins += 1
                self.blackjacks += 1
                self.result = "Blackjack! You win!"

    @property
    def player_hand(self):
        """Return the currently active player hand."""
        return self.player_hands[self.active_hand]

    def can_split(self):
        """Return True if the player has two cards of equal point value and hasn't split yet."""
        if self.over or self.is_split or len(self.player_hands[0]) != 2:
            return False
        val1 = hand_value([self.player_hands[0][0]])
        val2 = hand_value([self.player_hands[0][1]])
        return val1 == val2

    def split(self):
        """Split an identical-value two-card hand into two separate hands."""
        if not self.can_split():
            return
        card1, card2 = self.player_hands[0]
        self.player_hands = [
            [card1, self.deck.pop()],
            [card2, self.deck.pop()],
        ]
        self.is_split = True
        self.active_hand = 0

    def _advance_hand(self):
        """Move to the next split hand, or finish the round with the dealer."""
        if self.active_hand + 1 < len(self.player_hands):
            self.active_hand += 1
        else:
            self._finish_round()

    def hit(self):
        """Deal one card to the active hand."""
        if self.over:
            return
        self.player_hand.append(self.deck.pop())
        if hand_value(self.player_hand) > 21:
            self._advance_hand()

    def stand(self):
        """End turn on the active hand and advance to the next hand or dealer."""
        if self.over:
            return
        self._advance_hand()

    def _finish_round(self):
        """Play out the dealer's hand (if needed) and score all player hands."""
        self.over = True

        # Dealer only draws if at least one player hand did not bust
        if any(hand_value(h) <= 21 for h in self.player_hands):
            while hand_value(self.dealer_hand) < 17:
                self.dealer_hand.append(self.deck.pop())

        dealer_score = hand_value(self.dealer_hand)
        outcomes = []

        for idx, hand in enumerate(self.player_hands, start=1):
            player_score = hand_value(hand)
            prefix = f"Hand {idx}: " if self.is_split else ""

            if player_score > 21:
                self.losses += 1
                outcomes.append(f"{prefix}Bust! Dealer wins.")
            elif dealer_score > 21:
                self.wins += 1
                outcomes.append(f"{prefix}Dealer busts! You win!")
            elif player_score > dealer_score:
                self.wins += 1
                outcomes.append(f"{prefix}You win!")
            elif dealer_score > player_score:
                self.losses += 1
                outcomes.append(f"{prefix}Dealer wins.")
            else:
                self.ties += 1
                outcomes.append(f"{prefix}Push (Tie)!")

        self.result = " | ".join(outcomes)
