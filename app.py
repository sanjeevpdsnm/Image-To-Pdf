import streamlit as st
from PIL import Image
import io
from streamlit_sortables import sort_items

st.set_page_config(page_title="Image → PDF Pro", page_icon="📄", layout="wide")

# Glassmorphism CSS
st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
}

.glass{
background: rgba(255,255,255,0.1);
padding:25px;
border-radius:15px;
backdrop-filter: blur(10px);
border:1px solid rgba(255,255,255,0.2);
}

</style>
""", unsafe_allow_html=True)

st.title("📄 Image → PDF Converter Pro")

st.markdown('<div class="glass">Upload images and convert them into a professional PDF.</div>', unsafe_allow_html=True)

# SIDEBAR CONTROLS
st.sidebar.header("⚙️ PDF Settings")

orientation = st.sidebar.selectbox(
"Page Orientation",
["Portrait","Landscape"]
)

page_size = st.sidebar.selectbox(
"Page Size",
["A4","Letter","A3"]
)

compression = st.sidebar.slider(
"Image Compression %",
10,100,85
)

st.sidebar.markdown("---")
st.sidebar.info("Drag images below to reorder before converting.")

# HEY THIS IS THE CODE FOR UPLOADING FILES
uploaded_files = st.file_uploader(
"📂 Upload Images",
type=["jpg","jpeg","png"],
accept_multiple_files=True
)

if uploaded_files:

    images = []
    file_names = []

    for file in uploaded_files:
        img = Image.open(file).convert("RGB")
        images.append(img)
        file_names.append(file.name)

    st.subheader("🖼 Preview & Reorder")

    ordered = sort_items(file_names)

    ordered_images = []

    for name in ordered:
        index = file_names.index(name)
        ordered_images.append(images[index])
        st.image(images[index], width=50)

    st.divider()

    if st.button("👉Convert to PDF👈"):

        progress = st.progress(0)

        pdf_bytes = io.BytesIO()

        processed_images = []

        for i,img in enumerate(ordered_images):

            img = img.copy()

            if orientation == "Landscape":
                img = img.rotate(90, expand=True)

            # Compression
            buffer = io.BytesIO()
            img.save(buffer, format="JPEG", quality=compression)
            img = Image.open(buffer)

            processed_images.append(img)

            progress.progress((i+1)/len(ordered_images))

        processed_images[0].save(
            pdf_bytes,
            format="PDF",
            save_all=True,
            append_images=processed_images[1:]
        )

        pdf_bytes.seek(0)

        st.success("😎PDF Created Successfully!😎")

        st.download_button(
            "⬇️ Download PDF",
            pdf_bytes,
            file_name="images.pdf",
            mime="application/pdf"
        )