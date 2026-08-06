import os
from rag_engine import extract_text_from_pdf, ask_groq_with_context

def initialize_application():
    pdf_filename = "business_info.pdf"
    
    if not os.path.exists(pdf_filename):
        print(f"Error: File '{pdf_filename}' not found.")
        return

    print("Document reading in progress...")
    document_text = extract_text_from_pdf(pdf_filename)
    print("Application initialized successfully.\n")

    lead_data = {
        "name": None,
        "email": None,
        "phone": None
    }

    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Session terminated.")
            break

        response = ask_groq_with_context(user_input, document_text)
        print(f"\nAssistant: {response}\n")

        if not lead_data["name"]:
            lead_data["name"] = input("Assistant: May I have your full name? ")
        elif not lead_data["email"]:
            lead_data["email"] = input(f"Assistant: Thank you {lead_data['name']}. What is your email address? ")
        elif not lead_data["phone"]:
            lead_data["phone"] = input("Assistant: Please provide your contact number: ")
            print(f"\n[SYSTEM]: Lead recorded -> {lead_data}\n")

if __name__ == "__main__":
    initialize_application()