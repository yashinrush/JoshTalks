import fitz

pdf_path = r"c:\Users\ASUS\Desktop\joshtalks\New_Task Assignment _ AI Researcher Intern- Speech & Audio _ Josh Talks .pdf"
output_path = r"c:\Users\ASUS\Desktop\joshtalks\pdf_text.txt"
try:
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text() + "\n"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("Done")
except Exception as e:
    print(f"Error: {e}")
