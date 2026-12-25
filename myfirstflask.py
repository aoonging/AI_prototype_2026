from flask import Flask, flash, redirect, request, render_template, make_response, url_for
import json
import sys

app = Flask(__name__)

@app.route("/")
def helloworld():
    return "Hello, World! Krittaya"

@app.route("/aiprototype")
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

@app.route('/BoonyaratCV')
def boonyarat_cv():
    return render_template("BoonyaratCV.html")

# ===== เพิ่มตรงนี้ =====
@app.route('/receive_post',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

# =====================

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5002)