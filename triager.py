
import csv
import json
import re
from pydantic import ValidationError
from schema import Ticket


def mock_ai_response(complaint):
    complaint_lower = complaint.lower()

    equipment_list = [
        "MRI machine", "ventilator", "wheelchair", "thermometer",
        "CT scanner", "infusion pump", "ECG machine", "hospital bed",
        "oxygen concentrator", "printer", "X-ray machine",
        "defibrillator", "monitor", "suction machine",
        "weighing scale", "autoclave", "pulse oximeter",
        "operating table", "centrifuge"
    ]

    equipment = "unknown equipment"

    for item in equipment_list:
        if item.lower() in complaint_lower:
            equipment = item
            break

    # Extract hospital name
    hospital_match = re.search(
        r"\b([A-Z][a-z]+ Hospital)\b",
        complaint
    )

    hospital = hospital_match.group(1) if hospital_match else None

    # Determine urgency
    high_keywords = [
        "stopped working", "not powering on", "not functioning",
        "cannot be adjusted", "lost suction", "not working",
        "malfunctioning"
    ]

    medium_keywords = [
        "cracked", "blurry", "intermittent error", "flickering",
        "damaged cable", "not heating", "unusual noise",
        "broken side rail"
    ]

    low_keywords = [
        "loose handle", "paper jam", "inaccurate reading",
        "minor display issue"
    ]

    if any(word in complaint_lower for word in high_keywords):
        urgency = "high"
    elif any(word in complaint_lower for word in medium_keywords):
        urgency = "medium"
    elif any(word in complaint_lower for word in low_keywords):
        urgency = "low"
    else:
        urgency = "low"

    next_action = f"Arrange inspection of the {equipment}."

    return {
        "equipment": equipment,
        "urgency": urgency,
        "hospital": hospital,
        "next_action": next_action
    }


def triage_complaint(complaint):

    response = mock_ai_response(complaint)

    try:
        ticket = Ticket.model_validate(response)
        return ticket

    except ValidationError as error:
        print("Validation failed:")
        print(error)
        return None


def evaluate_dataset():

    total_fields = 0
    correct_fields = 0

    with open("data/complaints.csv", newline="") as file:
        reader = csv.DictReader(file)

        results = []

        for row in reader:

            prediction = triage_complaint(row["complaint"])

            if prediction is None:
                continue

            predicted = prediction.model_dump()

            expected_equipment = row["expected_equipment"]
            expected_urgency = row["expected_urgency"]
            expected_hospital = row["expected_hospital"].strip() or None

            equipment_correct = (
                predicted["equipment"] == expected_equipment
            )

            urgency_correct = (
                predicted["urgency"] == expected_urgency
            )

            hospital_correct = (
                predicted["hospital"] == expected_hospital
            )

            correct_fields += (
                int(equipment_correct)
                + int(urgency_correct)
                + int(hospital_correct)
            )

            total_fields += 3

            results.append({
                "id": row["id"],
                "complaint": row["complaint"],
                "predicted_equipment": predicted["equipment"],
                "expected_equipment": expected_equipment,
                "equipment_correct": equipment_correct,
                "predicted_urgency": predicted["urgency"],
                "expected_urgency": expected_urgency,
                "urgency_correct": urgency_correct,
                "predicted_hospital": predicted["hospital"] or "",
                "expected_hospital": expected_hospital or "",
                "hospital_correct": hospital_correct
            })

    with open("accuracy.csv", "w", newline="") as file:

        fieldnames = results[0].keys()
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    accuracy = (correct_fields / total_fields) * 100

    print("\nEvaluation complete!")
    print(f"Correct fields: {correct_fields}/{total_fields}")
    print(f"Overall field accuracy: {accuracy:.2f}%")
    print("Results saved to accuracy.csv")


def single_complaint():

    complaint = input("\nEnter complaint: ")

    ticket = triage_complaint(complaint)

    if ticket:
        print("\nStructured output:")
        print(json.dumps(ticket.model_dump(), indent=4))


if __name__ == "__main__":

    choice = input(
        "Enter 1 for single complaint or 2 for evaluation: "
    )

    if choice == "1":
        single_complaint()

    elif choice == "2":
        evaluate_dataset()

    else:
        print("Invalid choice.")
