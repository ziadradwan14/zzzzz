
from random import randbytes
from ecdsa import SECP256k1
import secrets
from Crypto.Hash import RIPEMD160
from hashlib import sha256

class Keys :

    def hash256 ( self , n ) :

        return sha256 ( sha256 ( n ).digest() ).digest()

    def hash160 ( self , n ) :

        return RIPEMD160.new ( n ).digest()


    def CreateKeys ( self ) :

        self.PrivateKey = secrets.randbits(256)

        curve = SECP256k1

        G = curve.generator

        UnCompressesPublicKey = self.PrivateKey * G

        Xpoint = UnCompressesPublicKey.x()

        Ypoint = UnCompressesPublicKey.y()

        if Xpoint % 2 == 0 :

            CompresssPublicKey = b"\02" + Xpoint.to_bytes( 32 , "big" )

        else :

            CompresssPublicKey = b"\03" + Xpoint.to_bytes( 32 , "big" )
        
        HashCompressPublicKey = self.hash160(CompresssPublicKey)

        MainPerfix = b"\x17"

        Address = MainPerfix + HashCompressPublicKey

        CheckSum = self.hash160(Address)[:4]

        Address = Address + CheckSum

        Num = int.from_bytes(Address, "big")

        BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

        Result = ""

        while Num > 0 :

            Num , Mod = divmod( Num , 58 )
            Result = BASE58[Mod] + Result

        self.PublicKey = Result

