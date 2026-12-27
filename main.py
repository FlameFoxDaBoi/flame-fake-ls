import time
import random
import threading
import os
import getpass

#README: This is a simple bash terminal emulator for educational purposes only. Passwords: !ntelC0RE

#ANSI color codes
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"
ICE_BLUE = "\033[38;2;195;230;255m"
access = True
#security watchdog thread to monitor access status
def security_watchdog():
    while True:
        if not access:
            print(f"\n{RED}[SECURITY BREACH] Access revoked. Shutting down...{RESET}")
            os._exit(0)
        time.sleep(0.0000001)
threading.Thread(target=security_watchdog, daemon=True).start()
#password resets at the start of the program to ensure security
password = ""
inAppPassword = ""
nmapIsInstalled = False
#access prompt
print(f"{GREEN}This is a private and/or restricted app. to continue, please allow access to the app with your password, then enter your in-app pasword when prompted.{RESET}")
print(f"{ICE_BLUE}Asking for access...{RESET}")
time.sleep(random.randint(1,5))
allow = input("Allow this app to make changes to your device? (Y/N) \n Windows Subsystem For Linux \n Publisher: Microsoft Corp., Kali Corp. \n Licensed = TRUE \n ").strip().lower()
if allow == "y":
    print(f"{ICE_BLUE}Allowed.{RESET}")
    access = True
elif allow == "n":
    access = False
    print(f"{ICE_BLUE}Not Allowed.")
    print(f"{RED}The proccess was canceled by the user. Restart the terminal to try again.{RESET}")
    time.sleep(0.1)
else:
    access = False
    #custom syntax error for unexpected input
    print(f"{RED}SYNTAX ERROR: unexpected '{allow}' at 'Allow this app to make changes to your device? (Y/N)' <- HERE{RESET}")
    time.sleep(0.1)
print("Allow this app to make changes to your device? (Y/N) \n FlameFox's Linux Subsystem Boot v0.0.1 \n Publisher: Unknown, traceback_file: github.com/user/flamefoxdaboi \n Licensed = .type(opensource)")
time.sleep(0.12)
tries = 0
#basic password loop with try limit to prevent brute force attacks
if access == True:
    while password != "!ntelC0RE" and access == True:
        print("Enter Your Password To Trust This App By [ERR: PUBLISHER_UNKNOWN (ERR-0)] \n", end = "")
        password = getpass.getpass("")
        time.sleep(0.12)
        if password != "!ntelC0RE":
            time.sleep(0.12)
            print(f"{RED}ACCESS DENIED{RESET}")
            tries += 1
        if tries > 10:
            print(f"{RED}!MALICOUS ACTIVITY ALERT! \n This computer has tried to log into @FlameFoxDaBoi too many times. \n Suspending computer control...{RESET}")
            access = False
            time.sleep(0.1)
        if tries == 10:
            print(f"{RED}!!WARNING!! \n THIS IS YOUR LAST TRY{RESET}")
            time.sleep(0.12)
    print(f"{ICE_BLUE}Accepted.")
    time.sleep(0.01)
    print(f"Redirecting...{RESET}")
    for i in range(0, 101, 10):
        bar = "█" * (i // 5) + "-" * (20 - (i // 5))
        print(f"{GREEN}Loading App [FlameFox's Linux Subsytem Boot v0.0.1 - Kali Boot]: [{bar}] {i}%\033[0m", end="\r")
        time.sleep(random.uniform(0.015, 0.2))
    print()
tries = 0
if access == True:
    while inAppPassword != "!ntelC0RE" and access == True:
        for char in "Enter the password for your bash account (flamefox5102_) ":
            #uses flush = True combined with for char in var to create a typing effect for the text
            print(f"{GREEN}{char}{RESET}", end = "", flush = True)
            time.sleep(0.005)
        print()
        print(GREEN, end = "")
        inAppPassword = getpass.getpass(f"{GREEN}Password: {RESET}")
        print(RESET, end = "")
        if inAppPassword != "!ntelC0RE":
            print(GREEN, end = "")
            inAppPassword = getpass.getpass(f"{GREEN}Incorrect password. Try again. No try limit set. Password: {RESET}")
            print(RESET, end = "")
    access = True
if access == True:
    print(f"{GREEN}FlameFox's Linux Subsytem Boot v0.0.1. Booting from: Kali Linux 2026.\nType 'sudo apt update latest' to get the latest updates. Type 'help' for a basic command list.{RESET}")
    while access ==  True:
        bash = input(f"{GREEN}bash$~{GREEN}").strip().lower() #main bash prompt for user, with .lower() to allow lower and uppercase
        if bash == "sudo apt update latest":
            time.sleep(0.5)
            print(f"{ICE_BLUE}Hit:1 https://kali.org kali-rolling InRelease")
            time.sleep(0.2)
            print(f"Hit:1 https://github.com git-release ?new flame-ls-kali{RESET}")
            time.sleep(1)
            for i in range(0, 101, 10):
                bar = "█" * (i // 10) + "-" * (10 - (i // 10))
                print(f"{GREEN}Downloading packages: [{bar}] {i}%\033[0m", end="\r")
                time.sleep(random.uniform(0.002, 3))
            print(f"\nYour terminal is up to date.{RESET}")
        elif bash == "sudo apt install nmap" and nmapIsInstalled == False:
            time.sleep(0.5)
            print(f"{ICE_BLUE}Hit:1 https://nmap.org nmap install -> bash{RESET}")
            time.sleep(0.8)
            for i in range(0, 101, 10):
                bar = "█" * (i // 10) + "-" * (10 - (i // 10))
                print(f"{GREEN}Downloading packages: [{bar}] {i}%\033[0m", end="\r")
                time.sleep(random.uniform(0.002, 3))
            nmapIsInstalled = True
            print(f"\n{GREEN}Nmap has been installed as app. Type 'nmap' to open this app's environment.{RESET}")
        elif bash == "sudo apt install nmap" and nmapIsInstalled == True:
            print(f"{RED}ERR-2: Library already installed. Type 'nmap' to open this app's environment.{RESET}")
        elif bash.startswith("ping "):
                target = bash[5:]
                print(f"{GREEN}Pinging {target}...")
                print("bash.expandcode(userview)")
                wait = random.uniform(0.1, 1.5)
                altWait = int(wait * 1000)
                if "@" in target:
                    print(f"[EMAIL-TRACK] sent 64 Bytes to {target} (usercode::&find[?ip])")
                    time.sleep(wait)
                    print(f"Respond from {target} ({altWait}ms)")
                    wait = random.uniform(0.1, 1.5)
                    altWait += int(wait * 1000)
                    time.sleep(wait)
                    print(f"Respond from {target} ({altWait}ms)")
                    wait = random.uniform(0.1, 1.5)
                    altWait += int(wait * 1000)
                    time.sleep(wait)
                    print(f"Respond from {target} ({altWait}ms)")
                    wait = random.uniform(0.1, 1.5)
                    altWait += int(wait * 1000)
                    time.sleep(wait)
                    print(f"Respond from {target} ({altWait}ms)")
                    print(f"Finished pinging {target} at {altWait}ms ", end = "")
                    overallPing = altWait/4
                    print(f"{target}'s current ping is {overallPing}{RESET}")
                elif "." in target:
                    if target.replace(".", "").isdigit() == True and target.count(".") == 3:
                        print(f"[IP-TRACK] sent 64 Bytes to {target} (method&token = direct2ip, $ipc)")
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        wait = random.uniform(0.1, 1.5)
                        altWait += int(wait * 1000)
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        wait = random.uniform(0.1, 1.5)
                        altWait += int(wait * 1000)
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        wait = random.uniform(0.1, 1.5)
                        altWait += int(wait * 1000)
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        print(f"Finished pinging {target} at {altWait}ms ", end = "")
                        overallPing = altWait/4
                        print(f"{target}'s current ping is {overallPing}{RESET}")
                    elif target.endswith((".com", ".org", ".net", ".gov", ".us", ".de", ".fa", ".onion")) and ".." not in target:
                        print(f"[DNS-RESOLVE] sent 64 Bytes to {target} (usercode::&find[?ip])")
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        wait = random.uniform(0.1, 1.5)
                        altWait += int(wait * 1000)
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        wait = random.uniform(0.1, 1.5)
                        altWait += int(wait * 1000)
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        wait = random.uniform(0.1, 1.5)
                        altWait += int(wait * 1000)
                        time.sleep(wait)
                        print(f"Respond from {target} ({altWait}ms)")
                        print(f"Finished pinging {target} at {altWait}ms ", end = "")
                        overallPing = altWait/4
                        print(f"{target}'s current ping is {overallPing}{RESET}")
                else:
                    print(f"{RESET}{RED}[ERR-4] unexpected '{target}' at 'ping {target}' <- HERE\nSyntax Error.\n{RESET}")
        elif bash == "end":
            print(F"{RED}[INSIDE_FORCE_CLOSE]Revoking access...{RESET}")
            time.sleep(random.uniform(0.1, 2))
            access = False
            time.sleep(0.1)
        elif bash == "help":
            print(f"{GREEN}==FlameFox's Linux Subsystem for Github Version 0.0.1 Command list==\n\nsudo apt update latest - Updates terminal to latest edition.\nsudo apt install <library> - Installs user specified library.\nping <ip/website/email> - Pings user specified server.\nhelp - Displays a basic command list.\nend - Ends the private bash terminal session and revokes access to the app.{RESET}")