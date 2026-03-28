# Import necessary libraries for data generation and simulation
import pandas as pd  # For creating and manipulating dataframes
import numpy as np  # For numerical operations
import random  # For generating random values


def generate_patient_data():
    """
    Generate fake patient data for 10 patients with realistic health metrics.
    Returns a pandas DataFrame with all patient information.
    """
    # Define list of realistic patient names
    names = ["John Miller", "Alice Chen", "Robert Davis", "Maria Garcia", "James Wilson",
             "Sarah Anderson", "Michael Brown", "Jennifer Taylor", "David Martinez", "Emily White"]
    
    # Create a list to store all patient data dictionaries
    patients_data = []
    
    # Loop through each patient number from 1 to 10
    for i in range(1, 11):
        # Create a dictionary for this patient with their health information
        patient = {
            "patient_id": f"P{str(i).zfill(3)}",  # Format ID as P001, P002, etc.
            "name": names[i - 1],  # Get name from the list
            "age": random.randint(55, 95),  # Random age between 55 and 95 years
            "hours_in_position": round(random.uniform(0.5, 4.5), 1),  # Random hours between 0.5 and 4.5
            "moisture_level": random.choice(["Dry", "Moist", "Wet"]),  # Random moisture condition
            "mobility": random.choice(["Normal", "Limited", "None"]),  # Random mobility level
            "ward": random.choice(["ICU", "General", "Elderly Care"])  # Random ward assignment
        }
        # Add this patient dictionary to the list
        patients_data.append(patient)
    
    # Convert the list of dictionaries into a pandas DataFrame
    df = pd.DataFrame(patients_data)
    
    # Return the complete patient dataframe
    return df


def refresh_patient_data(df):
    """
    Simulate real-time data refresh by slightly changing patient values.
    This makes hours_in_position and moisture_level change realistically.
    Returns the updated DataFrame.
    """
    # Create a copy of the dataframe to avoid modifying the original
    updated_df = df.copy()
    
    # Loop through each row in the dataframe
    for idx in range(len(updated_df)):
        # Increase hours_in_position by a small random amount (0 to 0.3 hours)
        updated_df.at[idx, "hours_in_position"] = round(
            updated_df.at[idx, "hours_in_position"] + random.uniform(0, 0.3), 1
        )
        
        # Randomly update moisture level with 30% probability
        if random.random() < 0.3:
            # Select a new moisture level randomly
            updated_df.at[idx, "moisture_level"] = random.choice(["Dry", "Moist", "Wet"])
        
        # Randomly update mobility with 10% probability (represents patient movement)
        if random.random() < 0.1:
            # Select new mobility level randomly
            updated_df.at[idx, "mobility"] = random.choice(["Normal", "Limited", "None"])
    
    # Return the updated dataframe with simulated real-time changes
    return updated_df


if __name__ == "__main__":
    # Generate initial patient data
    data = generate_patient_data()
    # Display the generated data
    print(data)
