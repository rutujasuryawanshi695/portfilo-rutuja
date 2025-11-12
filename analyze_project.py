from docx import Document
import json

# Read the complete document
doc = Document('/vercel/sandbox/uploads/projecti.docx')

# Extract all text
full_text = '\n'.join([p.text for p in doc.paragraphs])

# Save to a text file for easier analysis
with open('/vercel/sandbox/project_content.txt', 'w', encoding='utf-8') as f:
    f.write(full_text)

# Print first 15000 characters to understand structure
print(full_text[:15000])
print("\n\n=== DOCUMENT LENGTH ===")
print(f"Total characters: {len(full_text)}")
print(f"Total paragraphs: {len(doc.paragraphs)}")
