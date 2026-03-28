# Alert system for bedsore prevention - generates timely notifications


from datetime import datetime  # For getting current timestamp
from risk_engine import get_risk_score, get_risk_level  # Import risk calculation functions


def check_patient_risk(patient_dict):
    """
    Check a single patient's risk level and return risk information.
    Returns a dictionary with patient details and their risk categorization.
    """
    # Calculate the risk score using the risk engine
    risk_score = get_risk_score(patient_dict)
    
    # Convert numerical score to risk level category
    risk_level = get_risk_level(risk_score)
    
    # Create a dictionary with patient and risk information
    patient_with_risk = {
        "patient_id": patient_dict["patient_id"],  # Patient ID
        "name": patient_dict["name"],  # Patient name
        "ward": patient_dict["ward"],  # Which ward patient is in
        "age": patient_dict["age"],  # Patient's age
        "hours_in_position": patient_dict["hours_in_position"],  # Time in current position
        "moisture_level": patient_dict["moisture_level"],  # Current skin moisture
        "mobility": patient_dict["mobility"],  # Patient's mobility level
        "risk_score": risk_score,  # The numerical risk score (0-11)
        "risk_level": risk_level  # The category (LOW, MEDIUM, HIGH)
    }
    
    # Return the enriched patient data with risk information
    return patient_with_risk


def generate_alerts(patients_list):
    """
    Generate alerts for all patients in the list.
    Only HIGH and MEDIUM risk patients generate alerts.
    Returns a list of alert dictionaries.
    """
    # Create empty list to store all generated alerts
    alerts = []
    
    # Get current time for timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Loop through each patient in the provided list
    for patient in patients_list:
        # Check risk level for this patient
        patient_risk = check_patient_risk(patient)
        
        # Only create alerts for HIGH and MEDIUM risk patients
        if patient_risk["risk_level"] in ["HIGH", "MEDIUM"]:
            # Create an alert dictionary for this patient
            alert = {
                "timestamp": timestamp,  # When the alert was generated
                "patient_id": patient_risk["patient_id"],  # Patient identifier
                "patient_name": patient_risk["name"],  # Patient's name
                "ward": patient_risk["ward"],  # Patient's location
                "risk_level": patient_risk["risk_level"],  # Risk category
                "risk_score": patient_risk["risk_score"],  # Numerical score
                "hours_in_position": patient_risk["hours_in_position"],  # Time immobile
                "message": generate_alert_message(patient_risk)  # The alert text
            }
            
            # Add this alert to the alerts list
            alerts.append(alert)
    
    # Return all generated alerts (may be empty if no high/medium risk patients)
    return alerts


def generate_alert_message(patient_risk):
    """
    Generate a readable alert message based on patient's risk level.
    Message text changes based on how severe the risk is.
    Returns a formatted alert message string.
    """
    # Get patient information
    name = patient_risk["name"]  # Patient's name
    risk_level = patient_risk["risk_level"]  # Risk category
    hours = patient_risk["hours_in_position"]  # Hours in position
    ward = patient_risk["ward"]  # Patient's ward
    
    # Generate different messages based on risk level
    if risk_level == "HIGH":
        # HIGH risk gets the most urgent message
        message = f"🚨 CRITICAL: {name} ({ward}) is at HIGH risk! In position for {hours}h. REPOSITION NOW."
    elif risk_level == "MEDIUM":
        # MEDIUM risk gets a warning message
        message = f"⚠️ WARNING: {name} ({ward}) is at MEDIUM risk. In position for {hours}h. Check within 30 min."
    else:
        # LOW risk gets a standard message
        message = f"✓ {name} ({ward}) is at LOW risk. Continue monitoring."
    
    # Return the formatted message
    return message


def get_summary_stats(patients_list):
    """
    Generate summary statistics about the patient population.
    Counts how many patients fall into each risk category.
    Returns a dictionary with count information.
    """
    # Initialize counters for each risk level
    low_count = 0  # Count of LOW risk patients
    medium_count = 0  # Count of MEDIUM risk patients
    high_count = 0  # Count of HIGH risk patients
    
    # Loop through each patient
    for patient in patients_list:
        # Check this patient's risk level
        patient_risk = check_patient_risk(patient)
        
        # Increment the appropriate counter based on risk level
        if patient_risk["risk_level"] == "LOW":
            # Patient is LOW risk
            low_count += 1
        elif patient_risk["risk_level"] == "MEDIUM":
            # Patient is MEDIUM risk
            medium_count += 1
        else:  # "HIGH"
            # Patient is HIGH risk
            high_count += 1
    
    # Create summary dictionary with all counts
    summary = {
        "total_patients": len(patients_list),  # Total number of patients
        "low_risk_count": low_count,  # How many are LOW risk
        "medium_risk_count": medium_count,  # How many are MEDIUM risk
        "high_risk_count": high_count  # How many are HIGH risk
    }
    
    # Return the summary statistics
    return summary


if __name__ == "__main__":
    # Test the alert system with sample patient data
    test_patients = [
        {
            "patient_id": "P001",
            "name": "John Doe",
            "age": 72,
            "hours_in_position": 4.0,
            "moisture_level": "Moist",
            "mobility": "Limited",
            "ward": "ICU"
        },
        {
            "patient_id": "P002",
            "name": "Jane Smith",
            "age": 55,
            "hours_in_position": 1.5,
            "moisture_level": "Dry",
            "mobility": "Normal",
            "ward": "General"
        }
    ]
    
    # Generate alerts for test patients
    alerts = generate_alerts(test_patients)
    
    # Print all generated alerts
    for alert in alerts:
        # Print the alert message
        print(alert["message"])
