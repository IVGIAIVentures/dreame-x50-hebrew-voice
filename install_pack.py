"""Install the Hebrew (or original English) voice pack on a Dreame X50 Ultra over the Dreame cloud.
Uses the cloud client from SashaEee/Trouver_audio_install. Your password is only sent to Dreame."""
import sys, os, getpass, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tool", "app"))
from dreame_client import DreameCloud

MODEL = "dreame.vacuum.r2489p"
PACKS = {
    "hebrew": ("HE", "https://raw.githubusercontent.com/IVGIAIVentures/dreame-x50-hebrew-voice/main/hebrew_pack_AvriNeural.tar.gz",
               "4263c7c8522d8e8d0c14eaf1af863c63", 10988436),
    "english": ("EN", "https://oss.iot.dreame.life/dreame-product/resources/38cb6bd5627ceddcfb553938e2e8efa5",
                "38cb6bd5627ceddcfb553938e2e8efa5", 8029607),
}

def login():
    email = input("Dreame email: ").strip()
    pw = getpass.getpass("Dreame password (hidden while typing): ")
    for region in ("eu", "sg", "us", "ru", "cn"):
        c = DreameCloud(brand="dreame", region=region)
        try:
            c.login(email, pw)
            devs = [d for d in c.get_devices() if d["model"] == MODEL]
        except Exception as e:
            print(f"  region {region}: {e}"); continue
        if devs:
            print(f"Found in region {region}:", [(d["name"], d["did"]) for d in devs])
            return c, devs[0]
        print(f"  region {region}: no X50 Ultra ({MODEL}) in this account")
    sys.exit("No Dreame X50 Ultra found. This pack only fits model " + MODEL)

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "hebrew"
    c, dev = login()
    did = dev["did"]
    if mode == "status":
        print(c.voice_state(did)); return
    pid, url, md5, size = PACKS[mode]
    print("Installing", pid)
    print(c.install(did, pid, url, md5, size))
    for _ in range(40):
        time.sleep(5)
        st = c.voice_state(did); print(st, flush=True)
        if "success" in json.dumps(st) or "fail" in json.dumps(st):
            break

main()
