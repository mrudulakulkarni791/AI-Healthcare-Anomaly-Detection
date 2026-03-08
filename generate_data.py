import random

def generate_vitals():

    vitals = {
        "heart_rate": random.randint(60,120),
        "spo2": random.randint(85,100),
        "temperature": round(random.uniform(36,39),2),
        "bp": random.randint(90,160)
    }

    return vitals