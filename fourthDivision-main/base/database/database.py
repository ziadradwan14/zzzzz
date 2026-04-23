import os
import json


class BaseDB :

    def __init__( self ) :

        self.BasePath = "data"
        self.FilePath = "/".join( ( self.BasePath , self.FileName ) )
    
    def read ( self ) :

        if not os.path.exists ( self.FilePath ) :

            print("Not Found Path...")
            return False
        
        with open ( self.FilePath , "r" ) as file :

            row = file.readline()
        
        if len ( row ) > 0 :

            data = json.loads ( row )
        
        else :

            data = []
        
        return data 
    
    def write ( self , item ) :

        data = self.read()

        if data :

            data = data + item
        
        else :

            data = item 
        
        with open ( self.FilePath , "w+" ) as file :

            file.write( json.dumps ( data ) )
        

class AccountDB ( BaseDB ) :

    def __init__ ( self ) :

        self.FileName = "account"
        super().__init__()

class BlockChainDB ( BaseDB ) :

    def __init__ ( self ) :

        self.FileName = "blockchain"
        super().__init__()
    
    def LastBlock ( self ) :

        data = self.read()

        if data :

            return data[-1]

