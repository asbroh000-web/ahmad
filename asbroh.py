#!/usr/bin/env python3
# AS BROH v2.0 - Universal Downloader (Key Protected)
# Developed by AS AHMAD SHAMIM
# Telegram: https://t.me/as_tech_house

import os
import sys
import subprocess
import time
import re
import json
import hashlib
import requests
from datetime import datetime, timedelta

# ========== COLOR CODES ==========
R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
B = '\033[94m'
M = '\033[95m'
C = '\033[96m'
W = '\033[97m'
BR = '\033[1m'
RS = '\033[0m'

VERSION = "2.0"
KEYS_URL = "https://raw.githubusercontent.com/asbroh000-web/ahmad/main/keys.json"

def load_keys_from_github():
    try:
        response = requests.get(KEYS_URL, timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def verify_key(key):
    if not key:
        return False
    keys_data = load_keys_from_github()
    if not keys_data:
        return False
    for k in keys_data.get("keys", []):
        if k.get("key") == key:
            if "expiry" in k:
                try:
                    expiry = datetime.strptime(k["expiry"], "%Y-%m-%d %H:%M:%S")
                    if datetime.now() > expiry:
                        return False
                except:
                    pass
            if "limit" in k and k["limit"] > 0:
                if k.get("used", 0) >= k["limit"]:
                    return False
            return True
    return False

def update_key_usage(key):
    # This would require GitHub API - for now, we just track locally
    # But we can't update GitHub directly from user side
    # So we'll just track usage locally and show warning
    return True

def clear():
    os.system('clear')

def banner():
    clear()
    print(f"""{C}{BR}
    █████╗ ███████╗
   ██╔══██╗██╔════╝
   ███████║███████╗
   ██╔══██║╚════██║
   ██║  ██║███████║
   ╚═╝  ╚═╝╚══════╝

██████╗ ██████╗  ██████╗ ██╗  ██╗
██╔══██╗██╔══██╗██╔═══██╗██║  ██║
██████╔╝██████╔╝██║   ██║███████║
██╔══██╗██╔══██╗██║   ██║██╔══██║
██████╔╝██║  ██║╚██████╔╝██║  ██║
╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝

{RS}{Y}{BR}===========================================
{RS}{W}{BR}     UNIVERSAL VIDEO/AUDIO DOWNLOADER
{RS}{G}{BR}          KEY PROTECTED · v2.0
{RS}{Y}{BR}==========================================={RS}
{C}──────────────────────────────────────────────────{RS}
    """)

def authenticate():
    banner()
    print(f"{Y}{BR}🔐 KEY REQUIRED{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{W}Enter your key to use AS BROH{RS}")
    print(f"{Y}If you don't have key, contact developer.{RS}\n")
    
    key = input(f"{G}Enter Key: {RS}").strip()
    
    if not key:
        print(f"{R}❌ Key required!{RS}")
        return None
    
    if verify_key(key):
        print(f"{G}✅ Key Verified!{RS}")
        time.sleep(1)
        return key
    else:
        print(f"{R}❌ Invalid Key!{RS}")
        print(f"{Y}Contact developer to get a valid key.{RS}")
        time.sleep(2)
        return None

def install_everything():
    print(f"{Y}[*] Installing all dependencies...{RS}")
    os.system("pkg update -y 2>/dev/null")
    os.system("pkg upgrade -y 2>/dev/null")
    os.system("pkg install python ffmpeg wget -y 2>/dev/null")
    os.system("python -m pip install --upgrade pip 2>/dev/null")
    os.system("python -m pip install yt-dlp requests 2>/dev/null")
    print(f"{G}[+] All dependencies installed!{RS}")
    time.sleep(1)

def check_ytdlp():
    try:
        subprocess.run(["yt-dlp", "--version"], capture_output=True, check=True)
        return True
    except:
        return False

def check_ffmpeg():
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        return True
    except:
        return False

def clean_url(url):
    url = url.strip()
    if "youtube.com" in url or "youtu.be" in url:
        url = re.sub(r'[?&]si=[^&]*', '', url)
        url = re.sub(r'[?&]s=[^&]*', '', url)
        url = re.sub(r'[?&]feature=shared', '', url)
        url = re.sub(r'[?&]list=[^&]*', '', url)
        url = re.sub(r'[?&]index=[^&]*', '', url)
        url = re.sub(r'[?&]$', '', url)
        if "youtu.be" in url:
            video_id = url.split("/")[-1].split("?")[0]
            url = f"https://www.youtube.com/watch?v={video_id}"
    if "facebook.com" in url or "fb.watch" in url:
        url = re.sub(r'[?&]mibextid=[^&]*', '', url)
        url = re.sub(r'[?&]s=[^&]*', '', url)
        url = re.sub(r'[?&]t=[^&]*', '', url)
        url = re.sub(r'[?&]app=[^&]*', '', url)
        url = re.sub(r'[?&]ref=[^&]*', '', url)
        if "/share/" in url:
            match = re.search(r'/share/([a-zA-Z0-9]+)', url)
            if match:
                url = f"https://www.facebook.com/watch?v={match.group(1)}"
        if "/reel/" in url:
            match = re.search(r'/reel/([0-9]+)', url)
            if match:
                url = f"https://www.facebook.com/watch?v={match.group(1)}"
        url = re.sub(r'[?&]$', '', url)
    if "tiktok.com" in url or "vt.tiktok.com" in url:
        url = re.sub(r'[?&]_t=[^&]*', '', url)
        url = re.sub(r'[?&]_r=[^&]*', '', url)
        url = re.sub(r'[?&]lang=[^&]*', '', url)
        url = re.sub(r'[?&]$', '', url)
    if "instagram.com" in url:
        url = re.sub(r'[?&]igsh=[^&]*', '', url)
        url = re.sub(r'[?&]$', '', url)
    return url

def universal_convert(url):
    print(f"{Y}[!] Analyzing URL...{RS}")
    yt_match = re.search(r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})', url)
    if yt_match:
        video_id = yt_match.group(1)
        converted = f"https://www.youtube.com/watch?v={video_id}"
        print(f"{G}[+] Detected YouTube: {converted}{RS}")
        return converted
    fb_match = re.search(r'(?:facebook\.com/|fb\.watch/)(?:watch/?\?v=|share/|reel/)?([a-zA-Z0-9_/]+)', url)
    if fb_match and ("facebook" in url or "fb.watch" in url or "fb.com" in url):
        video_id = fb_match.group(1).split('/')[-1].split('?')[0]
        if video_id:
            converted = f"https://www.facebook.com/watch?v={video_id}"
            print(f"{G}[+] Detected Facebook: {converted}{RS}")
            return converted
    tk_match = re.search(r'(?:tiktok\.com/|vt\.tiktok\.com/)(?:@[a-zA-Z0-9_]+/video/|v/)([0-9]+)', url)
    if tk_match:
        video_id = tk_match.group(1)
        converted = f"https://www.tiktok.com/@user/video/{video_id}"
        print(f"{G}[+] Detected TikTok: {converted}{RS}")
        return converted
    tk_share_match = re.search(r'vt\.tiktok\.com/([a-zA-Z0-9]+)', url)
    if tk_share_match:
        print(f"{G}[+] Detected TikTok short link.{RS}")
        return url
    ig_match = re.search(r'(?:instagram\.com/|instagr\.am/)(?:p/|reel/|tv/)([a-zA-Z0-9_-]+)', url)
    if ig_match:
        post_id = ig_match.group(1)
        converted = f"https://www.instagram.com/p/{post_id}/"
        print(f"{G}[+] Detected Instagram: {converted}{RS}")
        return converted
    if "twitter.com" in url or "x.com" in url:
        print(f"{G}[+] Detected Twitter/X. Using yt-dlp.{RS}")
        return url
    if "pinterest.com" in url or "pin.it" in url:
        print(f"{G}[+] Detected Pinterest. Using yt-dlp.{RS}")
        return url
    if "vimeo.com" in url:
        print(f"{G}[+] Detected Vimeo. Using yt-dlp.{RS}")
        return url
    if "dailymotion.com" in url:
        print(f"{G}[+] Detected Dailymotion. Using yt-dlp.{RS}")
        return url
    if "google.com" in url or "chrome" in url or "gstatic" in url:
        print(f"{Y}[!] Google/Chrome link detected...{RS}")
        vid_match = re.search(r'[?&]vid=([^&]+)|[?&]video_id=([^&]+)|[?&]id=([^&]+)', url)
        if vid_match:
            vid = vid_match.group(1) or vid_match.group(2) or vid_match.group(3)
            if len(vid) == 11 and re.match(r'^[a-zA-Z0-9_-]+$', vid):
                converted = f"https://www.youtube.com/watch?v={vid}"
                print(f"{G}[+] Extracted YouTube ID: {vid}{RS}")
                return converted
    if re.search(r'\.(mp4|webm|mov|avi|mkv|flv|wmv|m4v)(\?.*)?$', url, re.I):
        print(f"{G}[+] Direct video link detected.{RS}")
        return url
    print(f"{Y}[!] Unknown platform. Trying yt-dlp generic...{RS}")
    return url

def get_platform(url):
    if "youtube.com" in url or "youtu.be" in url:
        return "YouTube"
    elif "facebook.com" in url or "fb.watch" in url:
        return "Facebook"
    elif "tiktok.com" in url or "vt.tiktok.com" in url:
        return "TikTok"
    elif "instagram.com" in url:
        return "Instagram"
    elif "twitter.com" in url or "x.com" in url:
        return "Twitter/X"
    elif "pinterest.com" in url or "pin.it" in url:
        return "Pinterest"
    elif "vimeo.com" in url:
        return "Vimeo"
    elif "dailymotion.com" in url:
        return "Dailymotion"
    else:
        return "Unknown"

def get_video_info(url):
    try:
        cmd = ["yt-dlp", "--dump-json", "--no-check-certificate", "--ignore-errors", url]
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = process.communicate(timeout=30)
        if process.returncode == 0 and stdout:
            return json.loads(stdout)
        return None
    except:
        return None

def download_video(url, quality_label, quality_code):
    url = clean_url(url)
    platform = get_platform(url)
    if platform == "Unknown":
        converted = universal_convert(url)
        if converted != url:
            url = converted
            platform = get_platform(url)
            if platform != "Unknown":
                print(f"{G}[+] Successfully converted to: {platform}{RS}")
            else:
                filename = url.split('/')[-1].split('?')[0]
                if '.' in filename:
                    download_path = f"/sdcard/Download/ASBROH_{filename}"
                    print(f"{Y}[!] Trying direct download...{RS}")
                    try:
                        cmd = ["wget", "-O", download_path, "--no-check-certificate", "--timeout=60", "--tries=10", url]
                        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                        for line in process.stderr:
                            if "%" in line:
                                sys.stdout.write(f"\r{Y}[Download] {line.strip()}{RS}")
                                sys.stdout.flush()
                        process.wait()
                        if process.returncode == 0:
                            print(f"\n{G}{BR}[✔] SUCCESS!{RS}")
                            print(f"{G}[+] File saved: {download_path}{RS}")
                            return
                    except:
                        pass
    print(f"{C}[+] Platform: {platform}{RS}")
    print(f"{C}[+] URL: {url}{RS}")
    print(f"{Y}[*] Checking video availability...{RS}")
    info = get_video_info(url)
    if info is None:
        print(f"{R}❌ Video not found!{RS}")
        print(f"{Y}Possible reasons:{RS}")
        print(f"{Y}  • Video is PRIVATE or DELETED{RS}")
        print(f"{Y}  • Region restricted (try VPN){RS}")
        print(f"{Y}  • Invalid URL{RS}")
        print(f"{Y}  • Need to login (cookies required){RS}")
        return
    title = info.get('title', 'Unknown')
    duration = info.get('duration', 0)
    duration_str = f"{duration//60}m {duration%60}s" if duration else "Unknown"
    print(f"{G}[+] Title: {title}{RS}")
    print(f"{G}[+] Duration: {duration_str}{RS}")
    if quality_code == "1":
        fmt = "best[height<=360]/best[height<=360]"
    elif quality_code == "2":
        fmt = "best[height<=480]/best[height<=480]"
    elif quality_code == "3":
        fmt = "best[height<=720]/best[height<=720]"
    else:
        fmt = "best[ext=mp4]/best[ext=webm]/best"
    download_path = f"/sdcard/Download/ASBROH_%(title)s.%(ext)s"
    cmd = [
        "yt-dlp",
        "-f", fmt,
        "-o", download_path,
        "--no-check-certificate",
        "--user-agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "--add-header", "Accept-Language:en-US,en;q=0.9",
        "--restrict-filenames",
        "--no-mtime",
        "--progress",
        "--newline",
        "--buffer-size", "64K",
        "--no-part",
        "--fragment-retries", "50",
        "--socket-timeout", "300",
        "--retries", "50",
        "--merge-output-format", "mp4",
        "--geo-bypass",
        "--geo-bypass-country", "US",
        "--ignore-errors",
        "--no-warnings",
        url
    ]
    print(f"\n{G}[+] Download Started{RS}")
    print(f"{C}[+] Quality: {quality_label}{RS}\n")
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
    last_percent = 0
    success = False
    error_msg = ""
    for line in process.stdout:
        line = line.strip()
        if "[download]" in line and "%" in line:
            match = re.search(r'(\d+\.\d+)%', line)
            if match:
                percent = float(match.group(1))
                if int(percent) > last_percent:
                    last_percent = int(percent)
                    sys.stdout.write(f"\r{Y}[Download] {percent:.1f}% complete{RS}")
                    sys.stdout.flush()
                    if percent >= 99.9:
                        success = True
        elif "Merging" in line:
            print(f"\n{M}[Merging] Audio + Video...{RS}")
        elif "has already been downloaded" in line:
            print(f"\n{G}[+] File already exists!{RS}")
            success = True
        elif "ERROR" in line:
            error_msg = line
    process.wait()
    print("\n")
    if success or process.returncode == 0:
        print(f"\n{G}{BR}[✔] SUCCESS!{RS}")
        print(f"{G}[+] File saved: /sdcard/Download/ASBROH_...{RS}")
        print(f"{G}[+] Title: {title}{RS}")
    else:
        print(f"\n{R}{BR}[✘] FAILED.{RS}")
        if error_msg:
            print(f"{R}Error: {error_msg}{RS}")
        else:
            stderr = process.stderr.read()
            if "403" in stderr or "Forbidden" in stderr:
                print(f"{Y}Reason: Region restricted. Try using VPN.{RS}")
            elif "404" in stderr or "Not Found" in stderr:
                print(f"{Y}Reason: Video not found. Check if it's public.{RS}")
            elif "Private" in stderr or "private" in stderr:
                print(f"{Y}Reason: Video is private. Cannot download.{RS}")
            elif "login" in stderr or "cookie" in stderr:
                print(f"{Y}Reason: Login required. Try using cookies.{RS}")
            else:
                print(f"{Y}Reason: Unknown error. Try 'Best' quality (option 4).{RS}")

def download_audio(url, quality_label):
    print(f"{Y}[+] Audio Only Mode Selected{RS}")
    print(f"{C}[+] Extracting audio from: {url}{RS}")
    url = clean_url(url)
    download_path = f"/sdcard/Download/ASBROH_AUDIO_%(title)s.%(ext)s"
    cmd = [
        "yt-dlp",
        "-f", "bestaudio",
        "-o", download_path,
        "--no-check-certificate",
        "--user-agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "--restrict-filenames",
        "--no-mtime",
        "--progress",
        "--newline",
        "--buffer-size", "64K",
        "--fragment-retries", "50",
        "--socket-timeout", "300",
        "--retries", "50",
        "--ignore-errors",
        "--no-warnings",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", "0",
        url
    ]
    print(f"\n{G}[+] Audio Extraction Started{RS}")
    print(f"{C}[+] Quality: {quality_label}{RS}\n")
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
    last_percent = 0
    success = False
    for line in process.stdout:
        line = line.strip()
        if "[download]" in line and "%" in line:
            match = re.search(r'(\d+\.\d+)%', line)
            if match:
                percent = float(match.group(1))
                if int(percent) > last_percent:
                    last_percent = int(percent)
                    sys.stdout.write(f"\r{Y}[Download] {percent:.1f}% complete{RS}")
                    sys.stdout.flush()
                    if percent >= 99.9:
                        success = True
        elif "Extracting" in line:
            print(f"\n{M}[Extracting] Audio from video...{RS}")
        elif "Converting" in line:
            print(f"\n{M}[Converting] to MP3...{RS}")
        elif "has already been downloaded" in line:
            print(f"\n{G}[+] File already exists!{RS}")
            success = True
    process.wait()
    print("\n")
    if success or process.returncode == 0:
        print(f"\n{G}{BR}[✔] SUCCESS!{RS}")
        print(f"{G}[+] Audio saved: /sdcard/Download/ASBROH_AUDIO_...mp3{RS}")
    else:
        print(f"\n{R}{BR}[✘] FAILED.{RS}")

def quality_menu(mode):
    while True:
        print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        if mode == "audio":
            print(f"{Y}{BR}   ⚡ SELECT AUDIO QUALITY{RS}")
        else:
            print(f"{Y}{BR}   ⚡ SELECT VIDEO QUALITY{RS}")
        print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        if mode == "audio":
            print(f"{B}   [1] Low Quality  (64kbps){RS}")
            print(f"{B}   [2] Medium       (128kbps){RS}")
            print(f"{B}   [3] High         (192kbps){RS}")
            print(f"{B}   [4] Best         (320kbps){RS}")
        else:
            print(f"{B}   [1] 360p (Small){RS}")
            print(f"{B}   [2] 480p (Medium){RS}")
            print(f"{B}   [3] 720p (HD){RS}")
            print(f"{B}   [4] Best (MP4){RS}")
        print(f"{R}   [0] Back{RS}")
        print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        choice = input(f"{W}Your Choice (1-4/0): {RS}").strip()
        if choice == "0":
            return None, None
        if choice in ["1", "2", "3", "4"]:
            if mode == "audio":
                quality_map = {"1":"Low (64kbps)", "2":"Medium (128kbps)", "3":"High (192kbps)", "4":"Best (320kbps)"}
            else:
                quality_map = {"1":"360p", "2":"480p", "3":"720p", "4":"Best"}
            return quality_map[choice], choice
        else:
            print(f"{R}Invalid! Enter 1-4 or 0.{RS}")
            time.sleep(1)

def download_from_url():
    banner()
    print(f"{R}{BR}═══ UNIVERSAL DOWNLOADER ═══{RS}\n")
    print(f"{Y}🌍 Paste ANY video URL - Auto-detects platform{RS}")
    print(f"{C}   • YouTube, Facebook, TikTok, Instagram, Twitter/X{RS}")
    print(f"{C}   • Pinterest, Vimeo, Dailymotion, and more!{RS}\n")
    url = input(f"{G}Enter URL: {RS}").strip()
    if not url.startswith("http"):
        print(f"{R}Error: Enter Valid URL!{RS}")
        time.sleep(1.5)
        return
    print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{Y}{BR}   📌 SELECT DOWNLOAD MODE{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{B}   [1] Video + Audio (MP4){RS}")
    print(f"{B}   [2] Audio Only (MP3){RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    mode_choice = input(f"{W}Your Choice (1-2): {RS}").strip()
    if mode_choice == "2":
        quality, qcode = quality_menu("audio")
        if quality:
            download_audio(url, quality)
            input(f"\n{W}Press Enter to return...{RS}")
    else:
        quality, qcode = quality_menu("video")
        if quality:
            download_video(url, quality, qcode)
            input(f"\n{W}Press Enter to return...{RS}")

def tutorial():
    banner()
    print(f"{C}{BR}═══════════════════════════════════{RS}")
    print(f"{Y}{BR}     📘 TUTORIAL - AS BROH v2.0{RS}")
    print(f"{C}═══════════════════════════════════{RS}\n")
    print(f"{W}🔹 How to use AS BROH Downloader:{RS}")
    print(f"{C}───────────────────────────────────{RS}")
    print(f"{W}1. Enter your key (provided by developer){RS}\n")
    print(f"{W}2. From Main Menu, select:{RS}")
    print(f"{B}   [1] Download Media{RS}\n")
    print(f"{W}3. Paste any video URL from:{RS}")
    print(f"{C}   • YouTube  • Facebook  • TikTok  • Instagram{RS}")
    print(f"{C}   • Twitter  • Pinterest  • Vimeo  • Dailymotion{RS}")
    print(f"{C}   • Any website with video{RS}\n")
    print(f"{W}4. Choose download mode:{RS}")
    print(f"{B}   [1] Video + Audio (MP4){RS}")
    print(f"{B}   [2] Audio Only (MP3){RS}\n")
    print(f"{W}5. Select video/audio quality:{RS}")
    print(f"{B}   [1] 360p (Small){RS}")
    print(f"{B}   [2] 480p (Medium){RS}")
    print(f"{B}   [3] 720p (HD){RS}")
    print(f"{B}   [4] Best Quality{RS}\n")
    print(f"{W}6. Download starts automatically!{RS}")
    print(f"{G}   File saved in: /sdcard/Download/{RS}\n")
    print(f"{G}{BR}✅ TIPS:{RS}")
    print(f"{C}• Use 'Best' quality if download fails{RS}")
    print(f"{C}• Check your internet connection{RS}")
    print(f"{C}• Private/Deleted videos won't download{RS}")
    print(f"{C}• Key expires after limit/date set by developer{RS}")
    print(f"{C}• Key works on ANY device!{RS}")
    print(f"{C}───────────────────────────────────{RS}")
    print(f"{Y}Made by AS AHMAD SHAMIM{RS}")
    print(f"{Y}Telegram: https://t.me/as_tech_house{RS}")
    input(f"\n{W}Press Enter to return to Menu...{RS}")

def main():
    if not check_ytdlp() or not check_ffmpeg():
        install_everything()
    
    key = authenticate()
    if key is None:
        print(f"{R}Access Denied!{RS}")
        print(f"{Y}Contact developer for a valid key.{RS}")
        print(f"{Y}Telegram: https://t.me/as_tech_house{RS}")
        time.sleep(3)
        sys.exit(1)
    
    while True:
        banner()
        print(f"{Y}{BR}   📌 MAIN MENU{RS}")
        print(f"{C} ────────────────────────────{RS}")
        print(f"{B}   [1] Download Media{RS}")
        print(f"{B}   [2] Read Tutorial{RS}")
        print(f"{R}   [0] Exit{RS}")
        print(f"{C} ────────────────────────────{RS}")
        print(f"{G}✅ VIDEO + AUDIO = MP4{RS}")
        print(f"{G}✅ AUDIO ONLY = MP3{RS}")
        print(f"{Y}🌍 ANY WEBSITE: SUPPORTED{RS}")
        print(f"{C}🔐 KEY: VERIFIED{RS}")
        print(f"{C}📱 Works on ANY device!{RS}")
        print(f"{Y}Made by AS AHMAD SHAMIM{RS}")
        print(f"{Y}Telegram: https://t.me/as_tech_house{RS}")
        
        choice = input(f"{W}Your Choice (0-2): {RS}").strip()
        
        if choice == "1":
            download_from_url()
        elif choice == "2":
            tutorial()
        elif choice == "0":
            banner()
            print(f"{R}{BR}🚀 Exiting AS BROH.{RS}")
            print(f"{C}❤️  Stay Safe!{RS}\n")
            sys.exit(0)
        else:
            print(f"{R}Invalid Input!{RS}")
            time.sleep(1.5)

if __name__ == "__main__":
    main()
