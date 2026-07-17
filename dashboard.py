import json


HISTORY_FILE = "static/history.json"



def get_dashboard_data():


    try:

        with open(HISTORY_FILE, "r") as f:

            history = json.load(f)


    except:

        history = []



    total = len(history)



    if total > 0:


        average_confidence = round(

            sum(
                item["confidence"]
                for item in history
            ) / total,

            2

        )


        parts = [

            item["part"]

            for item in history

        ]


        most_detected = max(

            set(parts),

            key=parts.count

        )


    else:


        average_confidence = 0

        most_detected = "No Data"




    return {


        "total": total,


        "average": average_confidence,


        "most_detected": most_detected,


        "status": "ACTIVE"

    }