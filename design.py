'Red Card 0', 
'Green Card 0',
'Blue Card 0', 
'Yellow Card 0', 
'Red Card 1',
'Green Card 1', 
'Blue Card 1', 
'Yellow Card 1', 
'Red Card 1', 
'Green Card 1', 
'Blue Card 1', 
'Yellow Card 1', 
'Red Card 2', 
'Green Card 2', 
'Blue Card 2', 
'Yellow Card 2', 
'Red Card 2', 
'Green Card 2', 
'Blue Card 2', 
'Yellow Card 2', 
'Red Card 3', 
'Green Card 3', 
'Blue Card 3', 
'Yellow Card 3', 
'Red Card 3', 
'Green Card 3', 
'Blue Card 3', 
'Yellow Card 3', 
'Red Card 4', 
'Green Card 4',
'Blue Card 4', 
'Yellow Card 4', 
'Red Card 4', 
'Green Card 4', 
'Blue Card 4', 
'Yellow Card 4',
'Red Card 5', 
'Green Card 5', 
'Blue Card 5', 
'Yellow Card 5', 
'Red Card 5', 
'Green Card 5', 
'Blue Card 5',
'Yellow Card 5', 
'Red Card 6', 
'Green Card 6', 
'Blue Card 6', 
'Yellow Card 6', 
'Red Card 6', 
'Green Card 6', 
'Blue Card 6', 
'Yellow Card 6', 
'Red Card 7', 
'Green Card 7', 
'Blue Card 7',
'Yellow Card 7',
'Red Card 7', 
'Green Card 7', 
'Blue Card 7', 
'Yellow Card 7', 
'Red Card 8',
'Green Card 8', 
'Blue Card 8', 
'Yellow Card 8', 
'Red Card 8',
'Green Card 8',
'Blue Card 8', 
'Yellow Card 8', 
'Red Card 9', 
'Green Card 9', 
'Blue Card 9', 
'Yellow Card 9', 
'Red Card 9',
'Green Card 9',
'Blue Card 9', 
def colours_values(colours, values):
  return colours, values
               
draw_pile = ['Red Card 0', 'Green Card 0','Blue Card 0', 'Yellow Card 0', 'Red Card 1', 'Green Card 1', 'Blue Card 1', 'Yellow Card 1', 'Red Card 1', 'Green Card 1', 'Blue Card 1', 'Yellow Card 1', 'Red Card 2', 'Green Card 2', 'Blue Card 2', 'Yellow Card 2', 'Red Card 2', 'Green Card 2', 'Blue Card 2', 'Yellow Card 2', 'Red Card 3', 'Green Card 3', 'Blue Card 3', 'Yellow Card 3', 'Red Card 3', 'Green Card 3', 'Blue Card 3', 'Yellow Card 3', 'Red Card 4', 'Green Card 4', 'Blue Card 4', 'Yellow Card 4', 'Red Card 4', 'Green Card 4', 'Blue Card 4', 'Yellow Card 4', 'Red Card 5', 'Green Card 5', 'Blue Card 5', 'Yellow Card 5', 'Red Card 5', 'Green Card 5', 'Blue Card 5', 'Yellow Card 5', 'Red Card 6', 'Green Card 6', 'Blue Card 6', 'Yellow Card 6', 'Red Card 6', 'Green Card 6', 'Blue Card 6', 'Yellow Card 6', 'Red Card 7', 'Green Card 7', 'Blue Card 7', 'Yellow Card 7', 'Red Card 7', 'Green Card 7', 'Blue Card 7', 'Yellow Card 7', 'Red Card 8', 'Green Card 8', 'Blue Card 8', 'Yellow Card 8', 'Red Card 8', 'Green Card 8', 'Blue Card 8', 'Yellow Card 8', 'Red Card 9', 'Green Card 9', 'Blue Card 9', 'Yellow Card 9', 'Red Card 9', 'Green Card 9', 'Blue Card 9', 'Yellow Card 9', 'Red Skip Card', 'Green Skip Card', 'Blue Skip Card', 'Yellow Skip Card', 'Red Skip Card', 'Green Skip Card', 'Blue Skip Card', 'Yellow Skip Card', 'Red Reverse Card', 'Green Reverse Card', 'Blue Reverse Card', 'Yellow Reverse Card', 'Red Reverse Card', 'Green Reverse Card', 'Blue Reverse Card', 'Yellow Reverse Card', 'Red +2 Card', 'Green +2 Card', 'Blue +2 Card', 'Yellow +2 Card', 'Red +2 Card', 'Green +2 Card', 'Blue +2 Card', 'Yellow +2 Card', 'Red +4 Card', 'Green +4 Card', 'Blue +4 Card', 'Yellow +4 Card', 'Red Wild Card', 'Green Wild Card', 'Blue Wild Card', 'Yellow Wild Card']


#the list are the 7 cards each player has in their hands to play 
player1_cards = []
player2_cards = []
player3_cards = []

discard_pile = []    #discard_pile is the pile that cards are no longer being used 

def operate_player1():
  print()
  input("Player 1, enter 'continue' to pick your move! ")
  
  for card in player1_cards:
    print("Play", card) 
  print("[A] Enter your move")
  print("[B] Skip Turn")
  choice = input("Pick a category: ")
  print()

  if choice == 'B':
    operate_player2()
  elif choice == 'A':
    for card in player1_cards:
      print("Play", card)  
    choice = input("Enter your move: ")
    
    if choice == '1':
      print("Player 1:", player1_cards[0]) #the card from position 0 
      cards_selected = player1_cards[0]
      #add card to discard_pile and remove from player 1 cards, due to it being chosen
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
      print()
    elif choice == '2':
      print("Player 1 placed:", player1_cards[1])
      cards_selected = player1_cards[1]
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
    elif choice == '3':
      print("Player 1:", player1_cards[2])
      cards_selected = player1_cards[2]
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
      print()
    elif choice == '4':
      print("Player 1 placed:", player1_cards[3])
      cards_selected = player1_cards[3]
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
      print()
    elif choice == '5':
      print("Player 1 placed:", player1_cards[4])
      cards_selected = player1_cards[4]
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
      print()
    elif choice == '6':
      print("Player 1 placed: ",player1_cards[5])
      cards_selected = player1_cards[5]
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
      print()
    elif choice == '7':
      print("Player 1 placed:", player1_cards[6])
      cards_selected = player1_cards[6]
      discard_pile.append(cards_selected)
      player1_cards.remove(cards_selected)
      print()
      
  if len(player1_cards) == 6:
    print("Player 1, UNO!")
  elif len(player1_cards) == 5:
    print("Player 1 won!")
    print("Game Over")
    exit()
      
  operate_player2()


def operate_player2():
  print()
  input("Player 2, enter 'continue' to pick your move! ")
  
  for card in player2_cards:
    print("Play", card) 
  print("[A] Enter your move")
  print("[B] Skip Turn")
  choice = input("Pick a category: ")
  print()

  if choice == 'B':
    operate_player3()
  elif choice == 'A':
    for card in player2_cards:
      print("Play", card)  
    choice = input("Enter your move: ")
    
    if choice == '1':
      print("Player 2:", player2_cards[0]) 
      cards_selected = player2_cards[0]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
      print()
    elif choice == '2':
      print("Player 2 placed:", player2_cards[1])
      cards_selected = player2_cards[1]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
    elif choice == '3':
      print("Player 2:", player2_cards[2])
      cards_selected = player2_cards[2]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
      print()
    elif choice == '4':
      print("Player 2 placed:", player2_cards[3])
      cards_selected = player2_cards[3]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
      print()
    elif choice == '5':
      print("Player 2 placed:", player2_cards[4])
      cards_selected = player2_cards[4]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
      print()
    elif choice == '6':
      print("Player 2 placed: ",player2_cards[5])
      cards_selected = player2_cards[5]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
      print()
    elif choice == '7':
      print("Player 2 placed:", player2_cards[6])
      cards_selected = player2_cards[6]
      discard_pile.append(cards_selected)
      player2_cards.remove(cards_selected)
      print()
  if len(player2_cards) == 1:
      print("Player 2, UNO!")
  elif len(player2_cards) == 0:
      print("Player 2 won!")
  operate_player3()

  
def operate_player3():
  print()
  input("Player 3, enter 'continue' to pick your move! ")
  
  for card in player3_cards:
    print("Play", card) 
  print("[A] Enter your move")
  print("[B] Skip Turn")
  choice = input("Pick a category: ")
  print()

  if choice == 'B':
    operate_player1()
  elif choice == 'A':
    for card in player3_cards:
      print("Play", card)  
    choice = input("Enter your move: ")
    
    if choice == '1':
      print("Player 3:", player3_cards[0]) 
      cards_selected = player3_cards[0]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
      print()
    elif choice == '2':
      print("Player 3 placed:", player3_cards[1])
      cards_selected = player3_cards[1]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
    elif choice == '3':
      print("Player 3:", player3_cards[2])
      cards_selected = player3_cards[2]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
      print()
    elif choice == '4':
      print("Player 3 placed:", player3_cards[3])
      cards_selected = player3_cards[3]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
      print()
    elif choice == '5':
      print("Player 3 placed:", player3_cards[4])
      cards_selected = player3_cards[4]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
      print()
    elif choice == '6':
      print("Player 3 placed: ",player3_cards[5])
      cards_selected = player3_cards[5]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
      print()
    elif choice == '7':
      print("Player 3 placed:", player3_cards[6])
      cards_selected = player3_cards[6]
      discard_pile.append(cards_selected)
      player3_cards.remove(cards_selected)
      print()
    if len(player3_cards) == 1:
      print("Player 3, UNO!")
  elif len(player3_cards) == 0:
      print("Player 3 won!")
  operate_player1()




