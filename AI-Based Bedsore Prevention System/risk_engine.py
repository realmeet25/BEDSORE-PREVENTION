# Risk scoring engine based on simplified Braden Scale


def get_hours_risk_score(hours):
    """
    Calculate risk score based on how many hours patient has been in one position.
    More hours = higher risk. Returns a score from 0 to 3.
    """
    # If patient has been in position for 0-1 hours, risk is minimal (0 points)
    if hours <= 1:
        return 0
    # If patient has been in position for 1-2 hours, small risk (1 point)
    elif hours <= 2:
        return 1
    # If patient has been in position for 2-3 hours, moderate risk (2 points)
    elif hours <= 3:
        return 2
    # If patient has been in position for 3+ hours, high risk (3 points)
    else:
        return 3


def get_age_risk_score(age):
    """
    Calculate risk score based on patient age.
    Older patients have higher risk of bedsores. Returns a score from 0 to 2.
    """
    # Younger patients (under 60) have minimal risk (0 points)
    if age < 60:
        return 0
    # Middle-aged patients (60-75) have moderate risk (1 point)
    elif age <= 75:
        return 1
    # Elderly patients (75+) have high risk (2 points)
    else:
        return 2


def get_moisture_risk_score(moisture_level):
    """
    Calculate risk score based on skin moisture condition.
    Wet skin breaks down faster than dry skin. Returns a score from 0 to 2.
    """
    # Dry skin is healthy and has minimal risk (0 points)
    if moisture_level == "Dry":
        return 0
    # Moist skin is concerning, increases risk (1 point)
    elif moisture_level == "Moist":
        return 1
    # Wet skin accelerates breakdown, high risk (2 points)
    else:  # "Wet"
        return 2


def get_mobility_risk_score(mobility):
    """
    Calculate risk score based on patient's ability to move.
    Immobile patients cannot relieve pressure by moving. Returns a score from 0 to 3.
    """
    # Patients who can move normally can prevent bedsores (0 points)
    if mobility == "Normal":
        return 0
    # Patients with limited mobility cannot move easily (2 points)
    elif mobility == "Limited":
        return 2
    # Completely immobile patients have very high risk (3 points)
    else:  # "None"
        return 3


def get_risk_score(patient_dict):
    """
    Calculate total risk score by combining all individual risk factors.
    Takes a patient dictionary and returns the sum of all risk scores (0-11 max).
    """
    # Get the hours patient has been in current position
    hours = patient_dict["hours_in_position"]
    # Calculate risk points from time in position
    hours_score = get_hours_risk_score(hours)
    
    # Get the patient's age
    age = patient_dict["age"]
    # Calculate risk points from patient age
    age_score = get_age_risk_score(age)
    
    # Get the patient's current moisture level
    moisture = patient_dict["moisture_level"]
    # Calculate risk points from skin moisture
    moisture_score = get_moisture_risk_score(moisture)
    
    # Get the patient's mobility level
    mobility = patient_dict["mobility"]
    # Calculate risk points from patient mobility
    mobility_score = get_mobility_risk_score(mobility)
    
    # Add all individual scores together for total risk score
    total_score = hours_score + age_score + moisture_score + mobility_score
    
    # Return the combined risk score
    return total_score


def get_risk_level(risk_score):
    """
    Convert numeric risk score into readable risk level category.
    Returns one of: "LOW" (green), "MEDIUM" (orange), or "HIGH" (red).
    """
    # Scores 0-2 indicate low risk for bedsores
    if risk_score <= 2:
        return "LOW"
    # Scores 3-5 indicate medium risk requiring monitoring
    elif risk_score <= 5:
        return "MEDIUM"
    # Scores 6+ indicate high risk requiring immediate action
    else:
        return "HIGH"


def get_recommendation(patient_dict):
    """
    Provide specific nursing recommendations based on patient's risk level.
    Returns a string with actionable advice for the nurse. Recommendations
    are based on explainable rules, not a black box.
    """
    # Calculate the patient's total risk score
    risk_score = get_risk_score(patient_dict)
    
    # Get the risk level category (LOW, MEDIUM, or HIGH)
    risk_level = get_risk_level(risk_score)
    
    # Get patient mobility to personalize recommendation
    mobility = patient_dict["mobility"]
    
    # Get hours in position for specificity
    hours = patient_dict["hours_in_position"]
    
    # If HIGH risk, provide urgent action items
    if risk_level == "HIGH":
        # Start with the main recommendation about repositioning
        recommendation = "⚠️ URGENT: Reposition patient immediately (every 1-2 hours). "
        
        # Add specific advice if mobility is completely limited
        if mobility == "None":
            # Immobile patients need staff assistance
            recommendation += "Assist with position changes. "
        
        # If patient has been in position too long, emphasize urgency
        if hours > 3:
            # Very long immobility requires immediate action
            recommendation += "Use pressure relief surfaces (air mattress/foam). Monitor skin closely."
        else:
            # Give general monitoring advice
            recommendation += "Inspect skin for starting pressure marks."
        
        # Return the high-risk recommendation
        return recommendation
    
    # If MEDIUM risk, provide monitoring and preventive advice
    elif risk_level == "MEDIUM":
        # Start with monitoring recommendation
        recommendation = "⚠️ WARNING: Monitor closely. Reposition every 2 hours. "
        
        # Add specific advice if patient has limited mobility
        if mobility == "Limited":
            # Limited mobility patients need assistance planning
            recommendation += "Plan position changes with patient. "
        
        # If patient is elderly, emphasize skin inspection
        if patient_dict["age"] > 75:
            # Elderly patients need extra skin monitoring
            recommendation += "Check skin condition every hour."
        else:
            # General recommendation for moderate risk
            recommendation += "Use support pillows between pressure points."
        
        # Return the medium-risk recommendation
        return recommendation
    
    # If LOW risk, provide preventive maintenance advice
    else:  # "LOW"
        # Start with reassuring but still preventive message
        recommendation = "✓ LOW RISK: Continue routine care. Reposition every 3 hours. "
        
        # Add reminder to keep monitoring
        recommendation += "Monitor for any changes in mobility or skin condition."
        
        # Return the low-risk recommendation
        return recommendation


if __name__ == "__main__":
    # Example test of the scoring system with a sample patient
    test_patient = {
        "patient_id": "P001",
        "name": "John Doe",
        "age": 75,
        "hours_in_position": 3.5,
        "moisture_level": "Moist",
        "mobility": "Limited",
        "ward": "ICU"
    }
    
    # Calculate risk score for test patient
    score = get_risk_score(test_patient)
    # Convert score to risk level
    level = get_risk_level(score)
    # Get recommendation for this patient
    recommendation = get_recommendation(test_patient)
    
    # Print results for verification
    print(f"Risk Score: {score}")
    print(f"Risk Level: {level}")
    print(f"Recommendation: {recommendation}")
