

from flask import Blueprint , render_template , jsonify , request 
from flask_login import login_required
from base.blockchain import BlockChain
from flask_login import current_user
import time

blockchain = BlockChain()

main = Blueprint( "main" , __name__ )

@main.route("/")
@login_required
def home():
    return render_template("home.html")

@main.route("/transaction")
def transaction () :

    return render_template("transaction.html")

@main.route("/api/topup",methods=["POST"])
def topup () :
    data = request.get_json()
    amount = data.get("amount")

    try :
        amount = float(amount)
        if amount <= 0 :
            raise ValueError
    except ( TypeError , ValueError ) :
        return jsonify({"error":"Invailed Amount"}) , 400
    
    addAmount = blockchain.AddTransaction("SYSTEM",current_user.publickey,amount)
    if addAmount :
        return jsonify({"status":"success","add":"Add Block"}) , 201

    return jsonify({"status":"success","add":"Size Block Is < 3 "}) , 201

@main.route("/api/transfer",methods=["GET"])
def transfer () :
    
    txs = []
    
    for tx in blockchain.transaction :
        tx_copy = dict(tx)
        tx_copy["timestamp"] = time.time()
        txs.append(tx_copy)
    
    for block in blockchain.chain :
        if block.get("blockHeight") == 0:
            continue
            
        for tx in block["Txs"].values() :
            tx_copy = dict( tx )
            tx_copy["timestamp"] = block["blockHeader"]["timestamp"]
            txs.append(tx_copy)
    return jsonify({"chain":txs}),201



@main.route("/api/wallet" , methods=["GET"] )
def wallet () :
    return jsonify({
        "Balance" : blockchain.Balance(current_user.publickey) ,
        "Len" : len(blockchain.chain)
    }) , 201

@main.route("/api/newtransaction",methods=["POST"])
def NewTransaction () :

    data = request.get_json()
    ToAddress = data.get("ToAddress")
    Amount = data.get("Amount")

    try :

        amount = float(Amount)
        if amount <= 0 :
            raise ValueError
    except ( TypeError , ValueError ) :
        return jsonify({"error":"Invailed Transfer Amount."}) , 400
    
    if not ToAddress and not isinstance(ToAddress,str) :
        return jsonify({"error":"Invailed Recipient Address."}) , 400
    
    if blockchain.Balance( current_user.publickey ) < amount :
        return jsonify({"error":"Amount Is Not Enough."}) , 400
    
    newTransaction = blockchain.AddTransaction(current_user.publickey,ToAddress,Amount)

    if newTransaction :
        return jsonify({"status":"success","add":"Add Block"}) , 201

    return jsonify({"status":"success","add":"Size Block Is < 3 "}) , 201








