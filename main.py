import yt_dlp
import streamlit as st
import os

st.title("🎥 YouTube Video Downloader")

url = st.text_input("Enter YouTube URL")

if st.button("Get Video"):
    if url.strip() == "":
        st.error("Please enter a valid YouTube URL.")
    else:
        try:
            ydl_opts = {
                'format': 'best',  # best quality available
                'outtmpl': '%(title)s.%(ext)s',  # filename = video title
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
            st.video(url)
            st.success(f"Video name: {filename}")
            st.download_button(
                label="Download File",
                data=open(filename, "rb"),
                file_name=os.path.basename(filename),
                mime="video/mp4"
            )
        except Exception as e:
            st.error(f"Error: {str(e)}")

    