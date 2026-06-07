from flask import Flask,request,render_template
import requests
api_key="6d36292dd9728055fd624957b9c46c9c"
app=Flask(__name__)

@app.route("/")

def home():
    return render_template("home.html")

@app.route("/result",methods=["GET","POST"])
def result():
    city=request.form.get("city")
    
    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    result=requests.get(url)
    
    data=result.json()
    
    weather = data["weather"][0]["main"]
    min_temp = data["main"]["temp_min"]
    max_temp = data["main"]["temp_max"]
    humidity = data["main"]["humidity"]
    wind_speed=data["wind"]["speed"]
    

    return render_template("result.html",weather=weather,min_temp=min_temp,max_temp=max_temp,humidity=humidity,city=city)


app.run(debug=True)