import random

'''
This module contains the code of following 2 classes: Player(), SmartPlayer(LearningPlayer) and ImprovedLearningPlayer(LearningPlayer)\
    and the code of the function game(learningplayer, player2, rounds_).
'''

class Player:
    
    '''
    Player()'s instances represent a "naive" player in the 'nim 'game.
    Player()'s strategy in the game according to how many sticks available in the game:
        * 5-100 sticks: choose randomly between 1, 2, or 3
        * 2-4 sticks: choose in a way so that 1 stick is left (as then the other player will need to take the last stick and lose the game). \
            For example, if there are 4 sticks, choose 3
        * 1 stick: there is no choice but pick the last stick (and lose the game)
    '''
    
    
    def __init__(self):
        
        '''
        
        Create a list to keep track of win/lose outcomes.
        
        '''       
        self.did_win_list = []
    
    
    def play(self, sticks):
        
        '''
        
    Parameters
    ----------
    sticks : integer
        Number of sticks left in the game.
    Returns
    -------
        Number of sticks player takes according to the strategy.

        
        
        '''
        
        if sticks >= 5 and sticks <= 100:
            return random.randint(1, 3)
            
        elif sticks == 2 or sticks == 1:
            return 1
    
        elif sticks == 3:
            return 2
        
        elif sticks == 4:
            return 3
      
        
    def outcome(self, did_win):
        
        '''
        
        Keep track of win/lose outcomes.
        
        '''
        
        self.did_win_list.append(did_win)
    
        
    def winning_percentage(self, n_games = None):
        
            '''
            Show the winning percentage of the player for the last n games.
            If the argument is not given, then calculate the winning percentage based on all rounds it has played
            
            Parameters
            ----------
            n_games : integer
                The number of last n games used to calculate the winning percentage.
            Returns
            -------
            winning_perc : float, in the range of [0,1]  
            
            The winning percentage of the player for the last n games.
                 
        
            '''
      
            if n_games == None:
                n_games = len(self.did_win_list)
          
            winning_perc = len(list(filter(None, self.did_win_list[-(n_games):])))/n_games
            return winning_perc
            
        
class SmartPlayer(Player):
    
    '''
    SmartPlayer(Player)'s instances represent a player who knows about the "winning positions" \
        and the corresponding winning strategy. The behaviour of an instance of SmartPlayer is the same as an instance of Player \
            except its playing strategy is as follows:
                * In the winning position: choose the right number of sticks to leave its opponent in the losing position
                * In the losing position:
                    - Only 1 stick left: there is no choice but pick the last stick (and lose the game)
                    - 3 or more sticks: randomly choose between 1, 2, 3 sticks
    '''
  
    def __init__(self):


        '''
        
        Create a list to keep track of win/lose outcomes.
        Create a list of losing positions (periodic sequence with a period 4).
        
        '''

        
        Player.__init__(self)
        
        self.lose_positions = [1]
        for i in range(1, 25):
            self.lose_positions.append(1 + i*4)        
    
    def play(self, sticks):
        
        '''
    Parameters
    ----------
    sticks : integer
        Number of sticks left in the game.
    Returns
    -------
        Number of sticks player takes according to the strategy.                
        
        '''

        if (sticks - 1) in self.lose_positions or sticks == 1:
            return 1        
        
        elif sticks in self.lose_positions:
            return random.randint(1, 3)
    
        elif (sticks - 2) in self.lose_positions:
            return 2
        
        elif (sticks - 3) in self.lose_positions:
            return 3
    
      
class LearningPlayer(Player):
    
    '''
    LearningPlayer(Player)'s instances represent a "learning" player who uses the following "reinforcement learning" strategy:
        When choosing the number of sticks to take, randomly select 1, 2 or 3 based on the following probability:
         
        Sticks available == 3-100:    
            * P(select 1) = max(1, net win for selecting 1)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)+max(1, net win for selecting 3)
            * P(select 2) = max(1, net win for selecting 2)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)+max(1, net win for selecting 3)
            * P(select 3) = max(1, net win for selecting 3)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)+max(1, net win for selecting 3)
    
         Sticks available == 2:  
            * P(select 1) = max(1, net win for selecting 1)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)
            * P(select 2) = max(1, net win for selecting 2)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)  
                                                             
         Sticks available == 1:  
             * There is no choice but pick the last stick (and lose the game)                                     
    '''

    
    def __init__(self):
        
        '''
        
        Create a list to keep track of win/lose outcomes.
        Create an dictionary where the key is the number of sticks available, and the value is another dict, \
        for which it keep track of the number of net wins attributed to each choice (1, 2 or 3).  
        Create a dictionary to keep track of all the moves for each game/round.
        
        '''       
        Player.__init__(self)
        self._net_wins = {}
        self._moves = {}
        
            
        for i in range(1, 101):
            self._net_wins[i] = {}
            
            for stickno in range(1, 4):
                self._net_wins[i][stickno] = 0
    
    def play(self, sticks):
        
        '''
    Parameters
    ----------
    sticks : integer
        Number of sticks left in the game.
    Returns
    -------
        Number of sticks player takes according to the strategy.
        
        
        '''
    
        if sticks == 1:
            self._moves[sticks] =  [1]
            return 1
        
        elif sticks == 2:
            prob_1 = max(1, self._net_wins[sticks][1])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]))
            prob_2 = max(1, self._net_wins[sticks][2])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]))
            move = random.choices([1, 2], weights = (prob_1, prob_2), k = 1)   
            self._moves[sticks] =  move
            return int(move[0])
        
        else:
            prob_1 = max(1, self._net_wins[sticks][1])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]) + max(1, self._net_wins[sticks][3]))
            prob_2 = max(1, self._net_wins[sticks][2])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]) + max(1, self._net_wins[sticks][3]))
            prob_3 = max(1, self._net_wins[sticks][3])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]) + max(1, self._net_wins[sticks][3]))
            move = random.choices([1, 2, 3], weights = (prob_1, prob_2, prob_3), k = 1)
            self._moves[sticks] =  move
    
            return int(move[0])
        
class ImprovedLearningPlayer(LearningPlayer):
    
    '''
    ImprovedLearningPlayer(LearningPlayer)'s instances represent a "learning" player who uses the following "reinforcement learning" strategy:
        When sticks available == 5-100, randomly select 1, 2 or 3 based on the following probability:  
            * P(select 1) = max(1, net win for selecting 1)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)+max(1, net win for selecting 3)
            * P(select 2) = max(1, net win for selecting 2)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)+max(1, net win for selecting 3)
            * P(select 3) = max(1, net win for selecting 3)/[max(1, net win for selecting 1)+max(1, net win for selecting 2)+max(1, net win for selecting 3)
    
         When sticks available == 2-4, choose in a way so that 1 stick is left (as then the other player will need to take the last stick and lose the game). \
             For example, if there are 4 sticks, choose 3
                                                            
         When sticks available == 1, then there is no choice but pick the last stick (and lose the game) 
 
    '''
     
    
    
    def play(self, sticks):
        
        '''
    Parameters
    ----------
    sticks : integer
        Number of sticks left in the game.
    Returns
    -------
        Number of sticks player takes according to the strategy.                
        
        '''
        
    
        if sticks == 1 or sticks == 2:
            self._moves[sticks] =  [1]
            return 1
        
        elif sticks == 4:
           self._moves[sticks] =  [3]
           return 3

        elif sticks == 3:
           self._moves[sticks] =  [2]
           return 2
       
        
        else:
            prob_1 = max(1, self._net_wins[sticks][1])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]) + max(1, self._net_wins[sticks][3]))
            prob_2 = max(1, self._net_wins[sticks][2])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]) + max(1, self._net_wins[sticks][3]))
            prob_3 = max(1, self._net_wins[sticks][3])/(max(1, self._net_wins[sticks][1]) + max(1, self._net_wins[sticks][2]) + max(1, self._net_wins[sticks][3]))
            move = random.choices([1, 2, 3], weights = (prob_1, prob_2, prob_3), k = 1)
            self._moves[sticks] =  move
    
            return int(move[0])
        
def game(learningplayer, player2, rounds_):
    
    '''
    
            Play the nim game between 2 players for (rounds_*(rounds_ + 1)/2)*100 times.
            
            Parameters
            ----------
            learningplayer : object
                Player 1's object. In this code, learningplayer is assumed to be some kind of a LearningPlayer.
            player2 : object
                Player 1's object. No assumptions.
            rounds : integer
                The number of rounds played. Note that the total number of rounds played is calculated \
                with (rounds_*(rounds_ + 1)/2)*100 .
            Returns
            -------
            for_graph : dictionary             
                A dictionary where learningplayer's winning percentage is stored for each number of rounds played.
            
            learningplayer._net_wins : dictionary               
                LearningPlayer's _net_wins's dictionary where we have keep track of the number of net wins \
                attributed to each choice of sticks drawn.
                              
    '''
      
    players = [learningplayer, player2]
    for_graph = {}
    
    for n in range(1, rounds_):
    
        for i in range(0, 100*rounds_):
            sticks = 100
    
            #randomly choose the starting player
            player_idx = random.sample([0,1], 2)
            active_player = players[player_idx[0]]
            passive_player = players[player_idx[1]]
            
            while sticks >= 0:
                move_ = active_player.play(sticks)
                sticks = sticks - move_     
    
                if sticks == 0:
                    active_player.outcome(False)
                    passive_player.outcome(True)
                    key_list = list(learningplayer._moves.keys())
                    value_list = list(learningplayer._moves.values())
                    
                    #Update _net_wins.
                    if passive_player == learningplayer:
                          for i in range(0, len(key_list)):
                            learningplayer._net_wins[key_list[i]][value_list[i][0]] += 1
                    else:
                          for i in range(0, len(key_list)):
                            learningplayer._net_wins[key_list[i]][value_list[i][0]] -= 1
    
                    break
    
    
                # switch players
                if active_player == learningplayer:
                    active_player = player2
                    passive_player = learningplayer
    
                else:
                    active_player = learningplayer
                    passive_player = player2
            
        for_graph[n] = learningplayer.winning_percentage() 
            
    return for_graph, learningplayer._net_wins