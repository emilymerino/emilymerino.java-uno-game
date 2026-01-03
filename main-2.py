from design import draw_pile

import random

from design import operate_player1
from design import operate_player2
from design import operate_player3

from design import player1_cards
from design import player2_cards
from design import player3_cards

from design import discard_pile

print("""Welcome to UNO! 
This game requires 3 players.
Pick which player you would like to be amongst your group!""")
print()

input("Enter 'play' to start the game! ")
print()

#note: add instructions for what each card does
#the UNO deck consists of 108 cards
#may remove: using the map () function matches the same position of the colours, the colours list and to the cards, the values list


#this determines the cards each player will receive by it being randomized from the draw_pile list
def disrepute_cards():
  while len(player1_cards) < 7:  #will stop up to 7 cards
    #the 7 cards will come from the draw_pile list
    cards_selected = random.choice(draw_pile)
    #the 7 cards from draw_pile will be added to player 1's cards list
    player1_cards.append(cards_selected)
    #the 7 cards will be removed from draw_pile from it now being in player1_cards list to be used
    draw_pile.remove(cards_selected)

  while len(player2_cards) < 7:
    cards_selected = random.choice(draw_pile)
    player2_cards.append(cards_selected)
    draw_pile.remove(cards_selected)
  while len(player3_cards) < 7:
    cards_selected = random.choice(draw_pile)
    player3_cards.append(cards_selected)
    draw_pile.remove(cards_selected)

  print("Players 1's cards: ")  #shows the 7 cards player 1 has
  print(*player1_cards, sep=", ")
  print()

  print("Player 2's cards: ")
  print(*player2_cards, sep=", ")
  print()

  print("Player 3's cards: ")
  print(*player3_cards, sep=", ")


disrepute_cards()
print()


#skip, reverse, +2, +4, and Wild Cards of any colour are not able to start the game
#it has to be a number of any colour
def operate_discard_pile():
  #from draw_pile, a card will be selected and will be represented as card_selected

  #card_selected = random.choice(draw_pile)
  card_selected = draw_pile[random.randrange(
      86
  )]  #new technique, 86 bc draw_pile has had 21 cards removed by player1-3 cards in their hands
  discard_pile.append(card_selected)
  draw_pile.remove(card_selected)

  #if any of the above cards do match the card_selected it will remain in draw_pile
  if card_selected == "Red Skip Card" or card_selected == "Green Skip Card" or card_selected == "Blue Skip Card" or card_selected == "Yellow Skip Card" or card_selected == "Red Reverse Card" or card_selected == "Green Reverse Card" or card_selected == "Blue Reverse Card" or card_selected == "Yellow Reverse Card" or card_selected == "Red +2 Card" or card_selected == "Green +2 Card" or card_selected == "Blue +2 Card" or card_selected == "Yellow +2 Card" or card_selected == "Red +4 Card" or card_selected == "Green +4 Card" or card_selected == "Blue +4 Card" or card_selected == "Yellow +4 Card" or card_selected == "Red Wild Card" or card_selected == "Green Wild Card" or card_selected == "Blue Wild Card" or card_selected == "Yellow Wild Card":
    operate_discard_pile()

  #if any of the above cards don't match the card-selected. The action operate_discard_pile will remove from draw_pile and into discard_pile to start the game
  else:
    card_selected = print("Discard pile:", card_selected)


operate_discard_pile()
print()

input("Player 1, enter 'start' to go first! ")


def plays():
  print("[1] Player 1")
  print("[2] Player 2")
  print("[3] Player 3")
  choice = input("Enter the player you are from 1-3: ")

  if choice == '1':
    operate_player1()
  elif choice == '2':
    operate_player2()
  elif choice == '3':
    operate_player3()


plays()


def cycle():
  playing = True
  while playing:
    operate_player1()
    operate_player2()
    operate_player3()


cycle()
_
