#laura gozzo
#2035565


class MyAI2(Player):
    def __init__( self ):
        Player.__init__( self )
        self.setName( 'MyAI2' )
    def take( self, card, state ):
        if self.coins <= 0:
            return True
        
        if len(self.collection) == 0:
            if self.penaltyWhenTake( card ) <= 7:
                return True
    
        if self.penaltyWhenTake( card ) <= self.penalty() + 4 :
            return True
        if self.penaltyWhenTake( card ) <= self.penalty() and (card.number >= 12 and card.coins < 5):
            return False
        if self.penaltyWhenTake( card ) <= self.penalty() and card.coins >= 5:
            return True

        return False
    