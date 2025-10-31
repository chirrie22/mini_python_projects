import random

def roll():
    min_value =2
    max_value = 6
    
    roll = random.randint(min_value,max_value)
    return roll

while True:
    players = input("enter the number of players(2-4): ")
    if players. isdigit():
        players=int(players)
        if  2 <=  players <=4:
            break
        else:
            print("must be 2-4 players")
            
    else:
        print("invalid choice try again")
 
            
            
max_score = 50
player_scores = [ 0 for _ in range(players)]



while max(player_scores)<max_score:
     for player_idx in range(players):
       print("\nplayer number", player_idx + 1, "turn just has started!")
       print("you total sscore is :",[player_idx],"\n")
       current_score = 0
        
        
       while True:   
          should_roll = input("would you like to roll (y/n)? ").lower()
          if should_roll.lower() !="y":
            break
             
      
          value = roll() 
          if value == 1:
             print("you rolled a 1! turn down") 
             current_score = 0
             break
          else:
              current_score += value
              print("  you rolled a", value)
              
          print("you score is", current_score)
       player_scores[player_idx]+= current_score
       print("your total sore:", player_scores[player_idx])
             
            
        
            
max_score = max(player_scores)        
winning_idx =player_scores.index(max_score)   
print("player number",winning_idx + 1,"is the winner of the score of:",max_score   )  
      