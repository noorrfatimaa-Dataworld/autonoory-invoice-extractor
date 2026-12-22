import io
import pandas as pd
import pdfplumber
import streamlit as st

st.set_page_config(
    page_title="AutoNoory | PDF Invoice Extractor", page_icon="📄"
)

st.title("📄 PDF Invoice to Excel Extractor")
st.write(
    "Upload your supplier or courier PDF bills and download a clean Excel sheet"
    " in seconds — built by **AutoNoory Studio**."
)

# File uploader (ek saath multiple PDFs upload karne ke liye)
uploaded_files = st.file_uploader(
    "Drag & Drop PDF Invoices Here", type="pdf", accept_multiple_files=True
)

if uploaded_files:
  all_data = []

  for file in uploaded_files:
    with pdfplumber.open(file) as pdf:
      text = pdf.pages[0].extract_text()
      lines = text.split("\n")

      supplier = lines[0] if lines else "Unknown"
      invoice_no = ""
      date = ""
      total_amount = ""

      for line in lines:
        if "Invoice No:" in line:
          invoice_no = line.replace("Invoice No:", "").strip()
        elif "Date:" in line:
          date = line.replace("Date:", "").strip()
        elif "Total Amount:" in line:
          total_amount = line.replace("Total Amount:", "").strip()

      all_data.append({
          "File Name": file.name,
          "Supplier": supplier,
          "Invoice Number": invoice_no,
          "Date": date,
          "Total Amount": total_amount,
      })

  df = pd.DataFrame(all_data)
  st.success(f"✅ {len(uploaded_files)} invoices extracted successfully!")
  st.dataframe(df, use_container_width=True)

  # Excel file ko download button ke liye tayyar karna
  output = io.BytesIO()
  with pd.ExcelWriter(output, engine="openpyxl") as writer:
    df.to_excel(writer, index=False)

  st.download_button(
      label="📥 Download Clean Excel (.xlsx)",
      data=output.getvalue(),
      file_name="extracted_invoices.xlsx",
      mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  )
