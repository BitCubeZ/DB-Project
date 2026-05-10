from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

def getConnectionToDb():
    return mysql.connector.connect(host ='localhost', user ='root', password = 'newpassword123', database = 'finalprojectalfa')

@app.route('/')
def main():
    return render_template("main.html")

@app.route('/users')
def get_users():
    con = getConnectionToDb()
    cursor = con.cursor(dictionary=True)

    cursor.execute("Select * from users")
    users = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template("users.html", users=users)

@app.route('/items')
def get_items():
    con = getConnectionToDb()
    cursor = con.cursor(dictionary=True)

    cursor.execute("Select * from items")
    items = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template("items.html", items=items)

@app.route('/trades')
def get_trades():
    con = getConnectionToDb()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT t.TradeId, s.Username AS Sender, r.Username AS Receiver, i.ItemName, ti.Quantity, t.Status FROM Trades t JOIN Users s ON t.SenderUserId = s.UserId JOIN Users r ON t.ReceiverUserId = r.UserId JOIN TradeItems ti ON t.TradeId = ti.TradeId JOIN Inventories inv ON ti.InventoryId = inv.InventoryId JOIN Items i ON inv.ItemId = i.ItemId ORDER BY t.TradeId;")
    trades = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template("trades.html", trades=trades)

@app.route('/inventory')
def inventory():
    con = getConnectionToDb()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT u.Username, i.ItemName,inv.Quantity FROM Inventories inv JOIN Users u ON inv.UserId = u.UserId JOIN Items i ON inv.ItemId = i.ItemId")
    inventory_data = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template("inventory.html", inventory=inventory_data)

@app.route('/totals')
def totals():
    con = getConnectionToDb()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT u.Username, SUM(inv.Quantity) AS TotalItems FROM Users u JOIN Inventories inv ON u.UserId = inv.UserId GROUP BY u.UserId ORDER BY TotalItems DESC;")
    results = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template("totals.html", results=results)

@app.route('/tradecount/<int:user_id>')
def trade_count(user_id):
    con = getConnectionToDb()
    cursor = con.cursor()

    try:
        cursor.execute("SELECT GetTradeCount(%s)", (user_id,))
        result = cursor.fetchone()
        return f"Trade count: {result[0]}"
    except Exception as e:
        return f"ERROR: {str(e)}"
    finally:
        cursor.close()
        con.close()

if __name__ == "__main__":
    print("CONNECTING TO DB...")
    app.run(debug=True)