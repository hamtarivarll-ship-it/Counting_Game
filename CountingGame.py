# in the name of god
class Counting_Game:
    FIRST_NUM=1
    def __init__(self):
        self.current_number=self.FIRST_NUM
        self.players=[1,2]
        self.current_player=0
        self.game_over=False
    def switch_player(self):
        if self.current_player==0:
            self.current_player=1
        else :
            self.current_player=0
    def ruset_game(self):
            if self.game_over==True:
                self.current_number=self.FIRST_NUM
                self.current_player=0
                self.game_over=False
                         
    def get_player_input(self):
        try :
            count=int(input("You can enter 1 to 3 numbers."))

            if count>=1 and count<=3:
                print("ok")
                
                for i in range(count):
                    print(self.current_number)
                    
                    if  self.current_number==21:
                        self.game_over=True
                    
                        print(f"{self.current_player+1} lost! The game is over!")
                        break
                    else:
                        self.current_number+=1
                    
            else:
                print(f"{self.current_player+1} you lose")
                self.game_over=True
        except ValueError:
            print("you have to return number")
            self.game_over=True
    def play(self):
        while True:
            while not self.game_over:
                
                if self.current_player==0:
                    print("players1:")
                    self.get_player_input()

                    if not self.game_over:
                        self.switch_player()
                else:
                    print("players2:")
                    self.get_player_input()
                    if not self.game_over:
                            self.switch_player()
            question=input("do you like to playe game egain?! yes or no")
                    
            if question.lower()=="yes":
                    self.ruset_game()
            else:
                    print("Thanks for playing!")
                    break

game=Counting_Game()
game.play()
            
    