from flask import Flask, render_template, request, send_file, redirect, url_for, session
from ultralytics import YOLO

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

import os
import shutil
import json

from datetime import datetime

from part_database import PART_DATABASE
from maintenance import get_maintenance_advice
from dashboard import get_dashboard_data



app = Flask(__name__)
app.secret_key = "hal_aircraft_secret_key"



# Load YOLO model

model = YOLO("best.pt")



# Paths

IMAGE_FOLDER = "static/images"

HISTORY_FILE = "static/history.json"


CURRENT_IMAGE = os.path.join(
    IMAGE_FOLDER,
    "current_original.jpg"
)


CURRENT_RESULT = os.path.join(
    IMAGE_FOLDER,
    "current_result.jpg"
)



# Create folders

os.makedirs(
    IMAGE_FOLDER,
    exist_ok=True
)



if not os.path.exists(HISTORY_FILE):

    with open(HISTORY_FILE, "w") as f:

        json.dump([], f)




@app.route("/")
def index():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "hal123":

            session["user"] = username

            return redirect(url_for("home"))

        else:
            return render_template(
                "login.html",
                error="Invalid Username or Password"
            )

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login"))
@app.route("/home", methods=["GET", "POST"])
def home():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        image = request.files["image"]




        # Save uploaded image

        image.save(CURRENT_IMAGE)





        # YOLO prediction

        results = model.predict(

            source=CURRENT_IMAGE,

            save=True

        )



        confidence = 0

        detection_text = "No Detection"



        if len(results[0].boxes) > 0:


            confidence = round(

                float(results[0].boxes.conf[0]) * 100,

                2

            )


            class_id = int(

                results[0].boxes.cls[0]

            )


            detection_text = model.names[class_id].lower()





        count = len(results[0].boxes)





        # Part information

        part_info = PART_DATABASE.get(

            detection_text,

            {

                "name": detection_text,

                "function": "Information not available",

                "material": "Unknown",

                "maintenance": "Manual inspection required"

            }

        )





        # Maintenance recommendation

        maintenance_info = get_maintenance_advice(

            confidence,

            detection_text

        )





        # Copy YOLO result image

        output_folder = results[0].save_dir



        for file in os.listdir(output_folder):


            if file.lower().endswith(

                (".jpg", ".jpeg", ".png")

            ):


                shutil.copy(

                    os.path.join(
                        output_folder,
                        file
                    ),

                    CURRENT_RESULT

                )


                break





        # Save history


        with open(HISTORY_FILE, "r") as f:

            history = json.load(f)




        history.append({

            "part": detection_text,

            "confidence": confidence,

            "date": datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            )

        })



        history = history[-20:]




        with open(HISTORY_FILE, "w") as f:

            json.dump(

                history,

                f,

                indent=4

            )





        # Dashboard data

        dashboard_data = get_dashboard_data()





        # PDF Report

        pdf_path = "static/detection_report.pdf"



        pdf = canvas.Canvas(

            pdf_path,

            pagesize=letter

        )



        pdf.drawString(
            100,
            750,
            "Aircraft Part Identifier Report"
        )


        pdf.drawString(
            100,
            700,
            f"Detected Part: {detection_text}"
        )


        pdf.drawString(
            100,
            650,
            f"Confidence: {confidence}%"
        )


        pdf.drawString(
            100,
            600,
            f"Condition: {maintenance_info['condition']}"
        )


        pdf.drawString(
            100,
            550,
            f"Risk Level: {maintenance_info['risk']}"
        )


        pdf.drawString(
            100,
            500,
            f"Recommendation: {maintenance_info['recommendation']}"
        )


        pdf.drawString(
            100,
            450,
            f"Date: {datetime.now()}"
        )


        pdf.save()






        return render_template(
    "index.html",
    result="current_result.jpg",
    detection=detection_text,
    confidence=confidence,
    count=count,
    report="detection_report.pdf",
    history=history,
    part_info=part_info,
    maintenance_info=maintenance_info,
    dashboard_data=dashboard_data,
    username=session["user"]
)





    return render_template(
    "index.html",
    history=[],
    dashboard_data=get_dashboard_data(),
    username=session["user"]
)





@app.route("/download")
def download():


    return send_file(

        CURRENT_RESULT,

        as_attachment=True

    )






if __name__ == "__main__":


    app.run(debug=True)