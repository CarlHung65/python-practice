from flask import Flask # 從 Flask 套件中匯入 Flask 類別
app=Flask(__name__) # __name__ 會根據程式是否被直接執行而有不同值，如果直接執行，則為 __main__

@app.route("/") # 函式的裝飾 (Decorator): 以函式為基礎，提供附加的功能
def home():
    return "Hello Flask"

@app.route("/test") # 網站路徑
def test():
    return "This is Test"


if __name__=="__main__": # 如果以主程式執行
    app.run() # 立刻啟動伺服器