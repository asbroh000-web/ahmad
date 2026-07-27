#!/usr/bin/env python3
# AS BROH v4.3 - Developer Info + Clickable Links
# Developed by AS AHMAD SHAMIM
# Telegram: https://t.me/asahmadshamim
# Channel: https://t.me/as_tech_house

import os
import sys
import subprocess
import time
import re
import json
import hashlib
import requests
from datetime import datetime

# ========== CONFIG ==========
VERSION = "4.3"
DEV_NAME = "AS AHMAD SHAMIM"
DEV_ID = "@asahmadshamim"
CHANNEL = "https://t.me/as_tech_house"
KEYS_URL = "https://raw.githubusercontent.com/asbroh000-web/ahmad/main/keys.json"
GITHUB_RAW = "https://raw.githubusercontent.com/asbroh000-web/ahmad/main/asbroh.py"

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

# ========== GLOBAL ==========
current_key = None

# ========== CLEAR ==========
def clear():
    os.system('clear')

# ========== BANNER ==========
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
{RS}{G}{BR}     DEV INFO · v4.3
{RS}{Y}{BR}==========================================={RS}
{C}──────────────────────────────────────────────────{RS}
    """)

# ========== CHECK DEPENDENCIES ==========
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

def install_dependencies():
    print(f"{Y}[*] Installing dependencies...{RS}")
    os.system("pkg update -y 2>/dev/null")
    os.system("pkg install python ffmpeg wget -y 2>/dev/null")
    os.system("python -m pip install yt-dlp requests 2>/dev/null")
    print(f"{G}[+] All dependencies installed!{RS}")
    time.sleep(1)

# ========== LIVE KEY CHECK ==========
def verify_key(key):
    if not key:
        return False, "KEY is empty"
    try:
        r = requests.get(KEYS_URL, timeout=10)
        if r.status_code != 200:
            return False, f"GitHub unreachable (HTTP {r.status_code})"
        data = r.json()
        for k in data.get("keys", []):
            if k.get("key") == key:
                if "expiry" in k:
                    exp = datetime.strptime(k["expiry"], "%Y-%m-%d %H:%M:%S")
                    if datetime.now() > exp:
                        return False, f"KEY expired on {k['expiry']}"
                if "limit" in k and k["limit"] > 0:
                    used = k.get("used", 0)
                    if used >= k["limit"]:
                        return False, f"KEY usage limit exceeded ({used}/{k['limit']})"
                return True, f"Welcome {k.get('username', 'User')}!"
        return False, "KEY not found in system"
    except Exception as e:
        return False, f"Network error: {e}"

# ========== UPDATE CHECK (NO AUTO LOOP) ==========
def check_update():
    try:
        r = requests.get(GITHUB_RAW, timeout=10)
        if r.status_code == 200:
            content = r.text
            m = re.search(r'VERSION\s*=\s*"([\d.]+)"', content)
            if m:
                latest = m.group(1)
                if latest != VERSION:
                    return True, latest, content
                return False, None, None
        return False, None, None
    except:
        return False, None, None

def perform_update():
    print(f"{Y}[!] Downloading update...{RS}")
    try:
        r = requests.get(GITHUB_RAW, timeout=10)
        if r.status_code == 200:
            with open("/sdcard/asbroh.py", "w") as f:
                f.write(r.text)
            print(f"{G}[+] Update downloaded!{RS}")
            print(f"{Y}[!] Please restart the tool manually.{RS}")
            print(f"{Y}[!] Run: python asbroh.py{RS}")
            time.sleep(3)
            sys.exit(0)
    except Exception as e:
        print(f"{R}[!] Update failed: {e}{RS}")
        return False

# ========== LIVE CHECK ==========
def live_check(show_banner=True):
    global current_key
    
    if show_banner:
        banner()
    
    print(f"{Y}{BR}🔍 LIVE SYSTEM CHECK{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    
    all_ok = True
    
    # Check 1: Dependencies
    print(f"{Y}[*] Dependencies...{RS}", end=" ")
    if not check_ytdlp() or not check_ffmpeg():
        print(f"{R}❌ Missing{RS}")
        print(f"{Y}[!] Required: yt-dlp and ffmpeg{RS}")
        fix = input(f"{G}Install now? (y/n): {RS}").strip().lower()
        if fix == "y":
            install_dependencies()
            print(f"{G}✅ Installed!{RS}")
        else:
            print(f"{R}❌ Cannot proceed.{RS}")
            return False
    else:
        print(f"{G}✅ OK{RS}")
    
    # Check 2: GitHub connection
    print(f"{Y}[*] GitHub connection...{RS}", end=" ")
    try:
        r = requests.get(KEYS_URL, timeout=5)
        if r.status_code == 200:
            print(f"{G}✅ OK{RS}")
        else:
            print(f"{R}❌ (HTTP {r.status_code}){RS}")
            print(f"{Y}[!] Check internet or try VPN{RS}")
            input(f"{W}Press Enter to retry...{RS}")
            return False
    except:
        print(f"{R}❌ Network error{RS}")
        print(f"{Y}[!] Check internet connection{RS}")
        input(f"{W}Press Enter to retry...{RS}")
        return False
    
    # Check 3: KEY status
    if current_key:
        print(f"{Y}[*] KEY status...{RS}", end=" ")
        valid, msg = verify_key(current_key)
        if valid:
            print(f"{G}✅ Active{RS}")
        else:
            print(f"{R}❌ {msg}{RS}")
            print(f"{Y}Contact Developer:{RS}")
            print(f"{Y}📱 {DEV_ID}{RS}")
            print(f"{Y}📢 {CHANNEL}{RS}")
            input(f"{W}Press Enter to exit...{RS}")
            return False
    else:
        print(f"{Y}[*] No KEY loaded{RS}")
        return False
    
    # Check 4: Update
    print(f"{Y}[*] Update check...{RS}", end=" ")
    has_update, latest, _ = check_update()
    if has_update:
        print(f"{G}✅ New version {latest} available{RS}")
        print(f"{Y}[!] Update available{RS}")
        fix = input(f"{G}Update now? (y/n): {RS}").strip().lower()
        if fix == "y":
            perform_update()
            return False
        else:
            print(f"{Y}[!] Skipping update{RS}")
    else:
        print(f"{G}✅ Latest version{RS}")
    
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{G}✅ All checks passed!{RS}")
    time.sleep(1)
    return True

# ========== REFRESH GALLERY ==========
def refresh_gallery():
    try:
        os.system("am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///sdcard/Download/ 2>/dev/null")
        os.system("cmd media scanner /sdcard/Download/ 2>/dev/null")
        print(f"{G}[+] Gallery refreshed!{RS}")
    except:
        pass

# ========== DOWNLOAD ==========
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
            vid = url.split("/")[-1].split("?")[0]
            url = f"https://www.youtube.com/watch?v={vid}"
    if "facebook.com" in url or "fb.watch" in url:
        url = re.sub(r'[?&]mibextid=[^&]*', '', url)
        url = re.sub(r'[?&]s=[^&]*', '', url)
        url = re.sub(r'[?&]t=[^&]*', '', url)
        url = re.sub(r'[?&]app=[^&]*', '', url)
        url = re.sub(r'[?&]ref=[^&]*', '', url)
        if "/share/" in url:
            m = re.search(r'/share/([a-zA-Z0-9]+)', url)
            if m:
                url = f"https://www.facebook.com/watch?v={m.group(1)}"
        if "/reel/" in url:
            m = re.search(r'/reel/([0-9]+)', url)
            if m:
                url = f"https://www.facebook.com/watch?v={m.group(1)}"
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

def convert_url(url):
    print(f"{Y}[!] Analyzing URL...{RS}")
    m = re.search(r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})', url)
    if m:
        return f"https://www.youtube.com/watch?v={m.group(1)}"
    m = re.search(r'(?:facebook\.com/|fb\.watch/)(?:watch/?\?v=|share/|reel/)?([a-zA-Z0-9_/]+)', url)
    if m and ("facebook" in url or "fb.watch" in url):
        vid = m.group(1).split('/')[-1].split('?')[0]
        if vid:
            return f"https://www.facebook.com/watch?v={vid}"
    m = re.search(r'(?:tiktok\.com/|vt\.tiktok\.com/)(?:@[a-zA-Z0-9_]+/video/|v/)([0-9]+)', url)
    if m:
        return f"https://www.tiktok.com/@user/video/{m.group(1)}"
    m = re.search(r'(?:instagram\.com/|instagr\.am/)(?:p/|reel/|tv/)([a-zA-Z0-9_-]+)', url)
    if m:
        return f"https://www.instagram.com/p/{m.group(1)}/"
    if re.search(r'\.(mp4|webm|mov|avi|mkv|flv|wmv|m4v)(\?.*)?$', url, re.I):
        return url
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
    else:
        return "Unknown"

def get_info(url):
    try:
        cmd = ["yt-dlp", "--dump-json", "--no-check-certificate", "--ignore-errors", url]
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        out, err = p.communicate(timeout=30)
        if p.returncode == 0 and out:
            return json.loads(out)
        return None
    except:
        return None

def download(url, quality_label, quality_code, quality_size):
    url = clean_url(url)
    platform = get_platform(url)
    if platform == "Unknown":
        converted = convert_url(url)
        if converted != url:
            url = converted
            platform = get_platform(url)
            if platform != "Unknown":
                print(f"{G}[+] Converted to: {platform}{RS}")
            else:
                fn = url.split('/')[-1].split('?')[0]
                if '.' in fn:
                    path = f"/sdcard/Download/ASBROH_{fn}"
                    print(f"{Y}[!] Direct download...{RS}")
                    try:
                        cmd = ["wget", "-O", path, "--no-check-certificate", "--timeout=60", "--tries=10", url]
                        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                        for line in p.stderr:
                            if "%" in line:
                                sys.stdout.write(f"\r{Y}[Download] {line.strip()}{RS}")
                                sys.stdout.flush()
                        p.wait()
                        if p.returncode == 0:
                            print(f"\n{G}{BR}[✔] SUCCESS!{RS}")
                            print(f"{G}[+] Saved: {path}{RS}")
                            refresh_gallery()
                            return
                    except:
                        pass
    print(f"{C}[+] Platform: {platform}{RS}")
    print(f"{C}[+] URL: {url}{RS}")
    print(f"{Y}[*] Checking video info...{RS}")
    info = get_info(url)
    if info is None:
        print(f"{R}❌ Video not found!{RS}")
        return
    title = info.get('title', 'Unknown')
    dur = info.get('duration', 0)
    dur_str = f"{dur//60}m {dur%60}s" if dur else "Unknown"
    print(f"{G}[+] Title: {title}{RS}")
    print(f"{G}[+] Duration: {dur_str}{RS}")
    if quality_code == "1":
        fmt = "best[height<=360]/best[height<=360]"
    elif quality_code == "2":
        fmt = "best[height<=480]/best[height<=480]"
    elif quality_code == "3":
        fmt = "best[height<=720]/best[height<=720]"
    else:
        fmt = "best[ext=mp4]/best[ext=webm]/best"
    path = f"/sdcard/Download/ASBROH_%(title)s.%(ext)s"
    cmd = [
        "yt-dlp",
        "-f", fmt,
        "-o", path,
        "--no-check-certificate",
        "--user-agent", "Mozilla/5.0",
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
    print(f"\n{G}[+] Downloading...{RS}")
    print(f"{C}[+] Quality: {quality_label} (~{quality_size}){RS}\n")
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
    last = 0
    success = False
    for line in p.stdout:
        line = line.strip()
        if "[download]" in line and "%" in line:
            m = re.search(r'(\d+\.\d+)%', line)
            if m:
                perc = float(m.group(1))
                if int(perc) > last:
                    last = int(perc)
                    sys.stdout.write(f"\r{Y}[Download] {perc:.1f}% complete{RS}")
                    sys.stdout.flush()
                    if perc >= 99.9:
                        success = True
        elif "Merging" in line:
            print(f"\n{M}[Merging]...{RS}")
        elif "has already been downloaded" in line:
            print(f"\n{G}[+] Already exists!{RS}")
            success = True
    p.wait()
    print("\n")
    if success or p.returncode == 0:
        print(f"\n{G}{BR}[✔] SUCCESS!{RS}")
        print(f"{G}[+] Saved: /sdcard/Download/ASBROH_...{RS}")
        print(f"{G}[+] Title: {title}{RS}")
        refresh_gallery()
    else:
        print(f"\n{R}{BR}[✘] FAILED.{RS}")

def download_audio(url, quality_label):
    print(f"{Y}[+] Audio Only{RS}")
    print(f"{C}[+] URL: {url}{RS}")
    url = clean_url(url)
    path = f"/sdcard/Download/ASBROH_AUDIO_%(title)s.%(ext)s"
    cmd = [
        "yt-dlp",
        "-f", "bestaudio",
        "-o", path,
        "--no-check-certificate",
        "--user-agent", "Mozilla/5.0",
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
    print(f"\n{G}[+] Extracting...{RS}")
    print(f"{C}[+] Quality: {quality_label}{RS}\n")
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
    last = 0
    success = False
    for line in p.stdout:
        line = line.strip()
        if "[download]" in line and "%" in line:
            m = re.search(r'(\d+\.\d+)%', line)
            if m:
                perc = float(m.group(1))
                if int(perc) > last:
                    last = int(perc)
                    sys.stdout.write(f"\r{Y}[Download] {perc:.1f}% complete{RS}")
                    sys.stdout.flush()
                    if perc >= 99.9:
                        success = True
        elif "Extracting" in line:
            print(f"\n{M}[Extracting]...{RS}")
        elif "Converting" in line:
            print(f"\n{M}[Converting]...{RS}")
        elif "has already been downloaded" in line:
            print(f"\n{G}[+] Already exists!{RS}")
            success = True
    p.wait()
    print("\n")
    if success or p.returncode == 0:
        print(f"\n{G}{BR}[✔] SUCCESS!{RS}")
        print(f"{G}[+] Saved: /sdcard/Download/ASBROH_AUDIO_...mp3{RS}")
        refresh_gallery()
    else:
        print(f"\n{R}{BR}[✘] FAILED.{RS}")

def quality_menu(mode):
    sizes = {
        "video": {"1": "~50 MB", "2": "~80 MB", "3": "~150 MB", "4": "~250 MB"},
        "audio": {"1": "~3 MB", "2": "~5 MB", "3": "~8 MB", "4": "~12 MB"}
    }
    while True:
        print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        if mode == "audio":
            print(f"{Y}{BR}   ⚡ SELECT AUDIO QUALITY{RS}")
        else:
            print(f"{Y}{BR}   ⚡ SELECT VIDEO QUALITY{RS}")
        print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        if mode == "audio":
            print(f"{B}   [1] Low (64kbps) - {sizes['audio']['1']}{RS}")
            print(f"{B}   [2] Medium (128kbps) - {sizes['audio']['2']}{RS}")
            print(f"{B}   [3] High (192kbps) - {sizes['audio']['3']}{RS}")
            print(f"{B}   [4] Best (320kbps) - {sizes['audio']['4']}{RS}")
        else:
            print(f"{B}   [1] 360p - {sizes['video']['1']}{RS}")
            print(f"{B}   [2] 480p - {sizes['video']['2']}{RS}")
            print(f"{B}   [3] 720p - {sizes['video']['3']}{RS}")
            print(f"{B}   [4] Best - {sizes['video']['4']}{RS}")
        print(f"{R}   [0] Back{RS}")
        print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        choice = input(f"{W}Your Choice (1-4/0): {RS}").strip()
        if choice == "0":
            return None, None, None
        if choice in ["1", "2", "3", "4"]:
            if mode == "audio":
                qmap = {"1":"Low (64kbps)", "2":"Medium (128kbps)", "3":"High (192kbps)", "4":"Best (320kbps)"}
            else:
                qmap = {"1":"360p", "2":"480p", "3":"720p", "4":"Best"}
            return qmap[choice], choice, sizes[mode][choice]
        else:
            print(f"{R}Invalid! Enter 1-4 or 0.{RS}")
            time.sleep(1)

def download_from_url():
    global current_key
    
    # LIVE CHECK before download
    if not live_check(show_banner=False):
        print(f"{R}❌ System check failed!{RS}")
        time.sleep(2)
        return
    
    banner()
    print(f"{R}{BR}═══ UNIVERSAL DOWNLOADER ═══{RS}\n")
    print(f"{Y}🌍 Paste ANY video URL{RS}")
    print(f"{C}   YouTube, Facebook, TikTok, Instagram, etc.{RS}\n")
    url = input(f"{G}Enter URL: {RS}").strip()
    if not url.startswith("http"):
        print(f"{R}Error: Valid URL needed!{RS}")
        time.sleep(1.5)
        return
    print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{Y}{BR}   📌 SELECT MODE{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{B}   [1] Video + Audio (MP4){RS}")
    print(f"{B}   [2] Audio Only (MP3){RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    mode = input(f"{W}Your Choice (1-2): {RS}").strip()
    if mode == "2":
        quality, qcode, size = quality_menu("audio")
        if quality:
            download_audio(url, quality)
            input(f"\n{W}Press Enter to return...{RS}")
    else:
        quality, qcode, size = quality_menu("video")
        if quality:
            download(url, quality, qcode, size)
            input(f"\n{W}Press Enter to return...{RS}")

def tutorial():
    banner()
    print(f"{C}{BR}═══════════════════════════════════{RS}")
    print(f"{Y}{BR}     📘 TUTORIAL - AS BROH v4.3{RS}")
    print(f"{C}═══════════════════════════════════{RS}\n")
    print(f"{W}📌 How to use:{RS}")
    print(f"{C}───────────────────────────────────{RS}")
    print(f"{W}1. Enter your KEY{RS}")
    print(f"{W}2. LIVE CHECK runs automatically{RS}")
    print(f"{W}3. Select [1] Download Media{RS}")
    print(f"{W}4. Paste any video URL{RS}")
    print(f"{W}5. Choose Video (MP4) or Audio (MP3){RS}")
    print(f"{W}6. Select quality{RS}")
    print(f"{W}7. Download starts automatically!{RS}")
    print(f"{G}   File saved in: /sdcard/Download/{RS}\n")
    print(f"{G}{BR}✅ TIPS:{RS}")
    print(f"{C}• LIVE CHECK runs before every action{RS}")
    print(f"{C}• Use 'Best' quality if download fails{RS}")
    print(f"{C}• KEY works on ANY device{RS}")
    print(f"{C}• Check Gallery after download{RS}")
    print(f"{C}• Use [3] to check for updates{RS}")
    print(f"{C}───────────────────────────────────{RS}")
    print(f"{Y}👨‍💻 Developer: {DEV_NAME}{RS}")
    print(f"{Y}📱 Telegram: {DEV_ID}{RS}")
    print(f"{Y}📢 Channel: {CHANNEL}{RS}")
    input(f"\n{W}Press Enter to return...{RS}")

# ========== MAIN ==========
def main():
    global current_key
    
    # STEP 1: Show Developer Info First
    banner()
    print(f"{Y}{BR}👨‍💻 DEVELOPER INFO{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{Y}Name: {DEV_NAME}{RS}")
    print(f"{Y}Telegram: {DEV_ID}{RS}")
    print(f"{Y}Channel: {CHANNEL}{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{W}Contact developer for KEY or support.{RS}")
    print(f"{W}Click on links above to open Telegram.{RS}\n")
    time.sleep(2)
    
    # STEP 2: LIVE CHECK - Dependencies
    print(f"{Y}{BR}🔍 LIVE SYSTEM CHECK{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    
    # Check dependencies
    print(f"{Y}[*] Dependencies...{RS}", end=" ")
    if not check_ytdlp() or not check_ffmpeg():
        print(f"{R}❌ Missing{RS}")
        print(f"{Y}[!] Required: yt-dlp and ffmpeg{RS}")
        fix = input(f"{G}Install now? (y/n): {RS}").strip().lower()
        if fix == "y":
            install_dependencies()
            print(f"{G}✅ Installed!{RS}")
        else:
            print(f"{R}❌ Cannot proceed.{RS}")
            time.sleep(2)
            sys.exit(1)
    else:
        print(f"{G}✅ OK{RS}")
    
    # Check GitHub connection
    print(f"{Y}[*] GitHub connection...{RS}", end=" ")
    try:
        r = requests.get(KEYS_URL, timeout=5)
        if r.status_code == 200:
            print(f"{G}✅ OK{RS}")
        else:
            print(f"{R}❌ (HTTP {r.status_code}){RS}")
            print(f"{Y}[!] Check internet or try VPN{RS}")
            time.sleep(2)
            sys.exit(1)
    except:
        print(f"{R}❌ Network error{RS}")
        print(f"{Y}[!] Check internet connection{RS}")
        time.sleep(2)
        sys.exit(1)
    
    # STEP 3: KEY verification
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{Y}{BR}🔐 ENTER KEY{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{W}Enter your key to use AS BROH{RS}")
    print(f"{Y}If you don't have key, contact developer above.{RS}\n")
    
    key = input(f"{G}Enter Key: {RS}").strip()
    if not key:
        print(f"{R}❌ KEY required!{RS}")
        print(f"{Y}Contact Developer:{RS}")
        print(f"{Y}📱 {DEV_ID}{RS}")
        print(f"{Y}📢 {CHANNEL}{RS}")
        time.sleep(3)
        sys.exit(1)
    
    print(f"{Y}[*] Verifying KEY...{RS}", end=" ")
    valid, msg = verify_key(key)
    if not valid:
        print(f"{R}❌ {msg}{RS}")
        print(f"{Y}Contact Developer:{RS}")
        print(f"{Y}📱 {DEV_ID}{RS}")
        print(f"{Y}📢 {CHANNEL}{RS}")
        time.sleep(3)
        sys.exit(1)
    else:
        print(f"{G}✅ {msg}{RS}")
        current_key = key
    
    # Show developer info again after verification
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{Y}👨‍💻 Developer: {DEV_NAME}{RS}")
    print(f"{Y}📱 Telegram: {DEV_ID}{RS}")
    print(f"{Y}📢 Channel: {CHANNEL}{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{G}✅ All checks passed!{RS}")
    time.sleep(2)
    
    # STEP 4: Main menu
    while True:
        banner()
        print(f"{Y}{BR}   📌 MAIN MENU{RS}")
        print(f"{C} ────────────────────────────{RS}")
        print(f"{B}   [1] Download Media{RS}")
        print(f"{B}   [2] Tutorial{RS}")
        print(f"{B}   [3] Check for Updates{RS}")
        print(f"{R}   [0] Exit{RS}")
        print(f"{C} ────────────────────────────{RS}")
        print(f"{G}✅ VIDEO + AUDIO = MP4{RS}")
        print(f"{G}✅ AUDIO ONLY = MP3{RS}")
        print(f"{Y}🌍 ANY WEBSITE: SUPPORTED{RS}")
        print(f"{C}🔐 KEY: VERIFIED (LIVE){RS}")
        print(f"{Y}👨‍💻 {DEV_NAME}{RS}")
        choice = input(f"{W}Your Choice (0-3): {RS}").strip()
        if choice == "1":
            download_from_url()
        elif choice == "2":
            tutorial()
        elif choice == "3":
            has_update, latest, _ = check_update()
            if has_update:
                print(f"{G}[+] New version {latest} available!{RS}")
                fix = input(f"{G}Update now? (y/n): {RS}").strip().lower()
                if fix == "y":
                    perform_update()
                else:
                    print(f"{Y}[!] Skipping update{RS}")
            else:
                print(f"{G}[+] You have the latest version ({VERSION}){RS}")
            input(f"\n{W}Press Enter to continue...{RS}")
        elif choice == "0":
            banner()
            print(f"{R}{BR}🚀 Exiting AS BROH.{RS}")
            print(f"{C}❤️  Stay Safe!{RS}\n")
            print(f"{Y}👨‍💻 Developer: {DEV_NAME}{RS}")
            print(f"{Y}📱 Telegram: {DEV_ID}{RS}")
            print(f"{Y}📢 Channel: {CHANNEL}{RS}\n")
            sys.exit(0)
        else:
            print(f"{R}Invalid Input!{RS}")
            time.sleep(1.5)

if __name__ == "__main__":
    main()
