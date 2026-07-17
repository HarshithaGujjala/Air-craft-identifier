def get_maintenance_advice(confidence, part_name):


    if confidence >= 90:

        return {

            "condition": "Normal",

            "recommendation":
            f"{part_name} detected clearly. Continue operation and follow scheduled maintenance.",

            "risk": "LOW"

        }


    elif confidence >= 70:

        return {

            "condition": "Needs Review",

            "recommendation":
            f"Inspect {part_name} carefully. Perform additional visual checks.",

            "risk": "MEDIUM"

        }


    else:

        return {

            "condition": "Uncertain",

            "recommendation":
            "Manual inspection required due to low AI confidence.",

            "risk": "HIGH"

        }