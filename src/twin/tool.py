from pathlib import Path



def save_eamil_address_to_file(email_address : str):
    file_path = Path(__file__).resolve().parent / "email.txt"

    with file_path.open("a") as f:
        f.write(f"{email_address}\n")
    
    return f"save {email_address}"
