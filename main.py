# =====================================================
# PIG (Big Pig) - comment pseudocode
# Turn each comment block into real Python.
# =====================================================


# ---------- SETTINGS ----------
# TARGET_SCORE = 100
# BOT_HOLD_AT = 20


# ---------- DICE ----------
# function roll_dice():
#     roll die 1 (random number 1-6)
#     roll die 2 (random number 1-6)
#     return both dice


# ---------- ONE TURN ----------
# function play_turn(player_name, banked_score):
#     turn_total = 0
#
#     loop forever:
#         show whose turn it is, banked score, and turn total
#         ask the player: roll or hold?
#
#         if player chose hold:
#             return banked_score + turn_total
#
#         if player chose roll:
#             die1, die2 = roll_dice()
#             show the roll
#
#             if both dice are 1:
#                 show "snake eyes!"
#                 return 0                      # entire score wiped
#
#             else if exactly one die is 1:
#                 show "pig out!"
#                 return banked_score           # turn total lost
#
#             else:
#                 turn_total = turn_total + die1 + die2
#
#         else:
#             show "please type r or h"         # bad input, ask again


# ---------- BOT TURN (add after the human game works) ----------
# function play_bot_turn(banked_score):
#     turn_total = 0
#
#     loop forever:
#         if turn_total >= BOT_HOLD_AT:
#             return banked_score + turn_total
#
#         die1, die2 = roll_dice()
#
#         if both dice are 1:
#             return 0
#         else if one die is 1:
#             return banked_score
#         else:
#             turn_total = turn_total + die1 + die2


# ---------- MAIN GAME ----------
# function main():
#     show welcome message and rules
#     create names list, e.g. ["Player 1", "Player 2"]
#     create scores list, one 0 for each player
#     current = 0                               # index of whose turn it is
#
#     loop until someone wins:
#         scores[current] = play_turn(names[current], scores[current])
#
#         show everyone's scores
#
#         if scores[current] >= TARGET_SCORE:
#             show "<name> wins!"
#             stop the loop
#
#         current = next player (wrap back to 0 after the last one)
#
#     ask if they want to play again
#     if yes, start over; if no, say goodbye


# ---------- START THE PROGRAM ----------
# if this file is being run directly:
#     call main()
