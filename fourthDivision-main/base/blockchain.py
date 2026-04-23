import sys
sys.path.append("C:/Users/user/OneDrive/Desktop/Semple Block")

from re import VERBOSE
from hashlib import sha256
import time , json 
from hashlib import sha256
from math import log
from base.database.database import BlockChainDB


#================== Create BlockHeader ===========================
class BlockHeader :

    def __init__ ( self , version , merkleroot , timestamp , bits ) :

        self.version = version
        self.merkleroot = merkleroot
        self.timestamp = timestamp 
        self.bits = bits

        self.nonce = 0
        self.hash = ""
    
    def hash256 ( self , n ) :

        return sha256 ( sha256 ( n ).digest() ).digest()
    
    def mini ( self ) :

        while ( self.hash[:3] ) != "000" :

            self.hash = self.hash256 (
                (
                    str ( self.version ) +
                    self.merkleroot +
                    str ( self.timestamp ) +
                    self.bits +
                    str ( self.nonce )
                ).encode()
            ).hex()
            self.nonce += 1
            print(f"nonce = {self.nonce}" , end="\r")
        print("End Mining.")


#======================= Create Block ====================================
class Block :

    def __init__ ( self , blockHeight , prevBlockHash , blockHeader , Txs ) :

        self.blockHeight = blockHeight 
        self.prevBlockHash = prevBlockHash
        self.blockHeader = blockHeader
        self.Txs = Txs

#====================== Create BlockChain =================================
class BlockChain :

    VERSION = 1

    def __init__ ( self ) :
        self.chain = []
        self.transaction = []
        self.GenesisBlock()

    def write ( self , block ) :

        addBlock = BlockChainDB()
        addBlock.write(block)

    
    def LastBlock ( self ) :

        return BlockChainDB().LastBlock()
    

    def hash256 ( self , n ) :

        return sha256(sha256(n).digest()).digest()
    
    def bytesNeeded ( self , l ) :
        if l == 0 :
            return 1
        return int(log(l,256)) + 1
    
    def intToLittleEndain ( self , n , l ) :
        return n.to_bytes(l,"little")

    def GenesisBlock ( self ) :

        blockHeight = 0
        prevBlockHash = "0" * 64

        self.transaction.append({
            "sender" : "SYSTEM" ,
            "recipient" : "YOU" ,
            "amount" : 50.00
        })

        self.AddBlock ( blockHeight , prevBlockHash )
    
    def AddBlock ( self , blockHeight , prevBlockHash ) :

        timestamp = time.time()
        bits = "ffff01f"

        for i in self.transaction :
            result = i['sender'].encode("utf-8")
            result += i["recipient"].encode("utf-8")
            result += str(i["amount"]).encode("utf-8")
        
        hashResult = self.hash256(result).hex()

        merkleroot = hashResult

        blockHeader = BlockHeader ( BlockChain.VERSION , merkleroot , timestamp , bits )
        blockHeader.mini()
        
        newDict = {f"{i+1}" : d for i , d in enumerate ( self.transaction ) }
        
        block = Block( blockHeight , prevBlockHash , blockHeader.__dict__ , newDict  ).__dict__
        self.write([block])
        self.chain.append(block)   
        self.transaction = []
    
    def AddTransaction ( self , sender , recipient , amount ) :

        transaction = {
            "sender" : sender ,
            "recipient" : recipient ,
            "amount" : amount
        }

        self.transaction.append(transaction)
        if len(self.transaction) == 3 :
            self.mini()
        return None
    
    def Balance ( self , address  ) :
        balacne = 0.0 
        for block in self.chain :
            for txs in block["Txs"].values() :

                if txs["sender"] == address :
                    balacne -= float(txs["amount"])  
                if txs["recipient"] == address :
                    balacne += float(txs["amount"]) 

        for block in self.transaction :
            if block["sender"] == address :
                balacne -= float(block["amount"])
            if block["recipient"] == address :
                balacne += float(block["amount"])

        return balacne 
    
    def mini ( self ) :

        lastBlock = self.chain[::-1]
        heightBlock = lastBlock[0]["blockHeight"] + 1
        prevBlockHash = lastBlock[0]["blockHeader"]["hash"]

        self.AddBlock( heightBlock , prevBlockHash )

