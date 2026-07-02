import network
import time

class Wordlist:
    def __init__(self):
        self.wordlist = {
            "1": "password",
            "2": "123456789",
            "3": "12345678",
            "4": "1q2w3e4r",
            "5": "sunshine",
            "6": "00000000",
            "7": "1234567890",
            "8": "computer",
            "9": "superman",
            "10": "internet",
            "11": "iloveyou",
            "12": "1qaz2wsx",
            "13": "baseball",
            "14": "whatever",
            "15": "princess",
            "16": "abcd1234",
            "17": "starwars",
            "18": "trustno1",
            "19": "password1",
            "20": "jennifer",
            "21": "michelle",
            "22": "mercedes",
            "23": "benjamin",
            "24": "11111111",
            "25": "samantha",
            "26": "victoria",
            "27": "alexander",
            "28": "987654321",
            "29": "asdf1234",
            "30": "1234qwer",
            "31": "qwertyuio",
            "32": "q1w2e3r4",
            "33": "elephant",
            "34": "garfield",
            "35": "chocolate",
            "36": "jonathan",
            "37": "football",
            "38": "maverick",
            "39": "midnight",
            "40": "88888888",
            "41": "creative",
            "42": "qwerty123",
            "43": "cocacola",
            "44": "passw0rd",
            "45": "liverpool",
            "46": "blink182",
            "47": "asdfghjkl",
            "48": "danielle",
            "49": "scorpion"
        }

def try_connect_wifi(ssid, password):
    timeout = 3
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    time.sleep(0.5)
    wifi.active(False)
    time.sleep(0.5)
    wifi.active(True)
    wifi.connect(ssid, password)
    while not wifi.isconnected() and timeout > 0:
        time.sleep(1)
        timeout -= 1
    if wifi.isconnected():
        print("WiFi is connected to: ", wifi.ifconfig())
        return True
    else:
        print("Connection Timeout")
        wifi.active(False)
        return False

def connect_wifi(wordlist, term):
    ssid = "TestWlan"
    password = wordlist.wordlist[str(term)]
    print(password)
    return try_connect_wifi(ssid, password)

wordlist_instance = Wordlist()
term = 0
while True:
    term += 1
    print(term)
    if connect_wifi(wordlist_instance, term):
        print("Password is Correct!")
        break
    print("Please try again")

