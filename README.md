# 🎥 YouTube Video Downloader

A simple and user-friendly web application built with Streamlit that allows you to download YouTube videos directly to your device.

## Features

- **Easy-to-use interface**: Simple web-based UI powered by Streamlit
- **High-quality downloads**: Downloads the best available quality
- **Video preview**: Preview the video before downloading
- **Direct download**: Download button for immediate file access
- **Error handling**: Robust error handling for invalid URLs or network issues

## Prerequisites

Before running this application, make sure you have Python installed on your system (Python 3.7 or higher recommended).

## Installation

1. **Clone or download the script** to your local machine

2. **Install required dependencies**:
   ```bash
   pip install streamlit yt-dlp
   ```

## Usage

1. **Start the application**:
   ```bash
   streamlit run your_script_name.py
   ```
   Replace `your_script_name.py` with the actual name of your Python file.

2. **Open your browser** and navigate to the URL shown in the terminal (typically `http://localhost:8501`)

3. **Enter a YouTube URL** in the text input field

4. **Click "Get Video"** to process the video

5. **Download the video** using the download button that appears after processing

## How It Works

1. The application uses `yt-dlp` (a YouTube downloader library) to extract video information
2. Videos are downloaded in the best available quality
3. Files are saved with the video title as the filename
4. The application provides a direct download link through Streamlit's download button

## Dependencies

- **streamlit**: Web framework for creating the user interface
- **yt-dlp**: YouTube video downloader and extractor

## Troubleshooting

### Common Issues:

1. **"Please enter a valid YouTube URL" error**:
   - Make sure you're entering a complete YouTube URL (e.g., `https://www.youtube.com/watch?v=VIDEO_ID`)

2. **Download errors**:
   - Check your internet connection
   - Verify the video is publicly available
   - Some videos may be restricted by region or age

3. **Module not found errors**:
   - Ensure all dependencies are installed: `pip install streamlit yt-dlp`



## Important Notes

- **Legal Compliance**: Only download videos that you have permission to download. Respect copyright laws and YouTube's Terms of Service.
- **Storage Space**: Downloaded videos will consume disk space. Clean up downloaded files regularly.
- **Internet Connection**: A stable internet connection is required for downloading videos.

## Limitations

- The application downloads videos to the server directory, not directly to the user's browser downloads folder
- Large videos may take time to process and download
- Some videos may be restricted and cannot be downloaded


## License

This project is for educational and personal use. Please respect YouTube's Terms of Service and applicable copyright laws when using this tool.

---

**Disclaimer**: This tool is intended for personal use only. Users are responsible for complying with YouTube's Terms of Service and applicable copyright laws.
