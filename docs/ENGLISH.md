# ScreenBridge on a tablet or PC

The handheld runs the game. The browser displays its screen and can send input.
Use only your own console or one you have permission to control. The menu labels below are in Portuguese.

## Install from this source tree

1. On a computer with Python 3.9 or newer, run `python3 tools/build_release.py` from the repository root. Use the **console** ZIP in `dist`. A browser needs no PC app.
2. Back up the game card. Power off the handheld and put the card in your computer. Copy **both** `ScreenBridge.sh` and the `ScreenBridge` folder from the ZIP directly into the card’s `ports` folder. Eject safely, reinsert and boot.
3. Use a trusted private network. A standard R36S needs a compatible USB Wi-Fi adapter in **OTG**, the data port. Connect both devices to the same network. Avoid guest networks and port forwarding.
4. Open **Ports → ScreenBridge**. First launch installs and starts sharing automatically. On the handheld choose **PIN de acesso → Ligar o PIN** before inviting anyone. Keep the four digits private. The PIN controls access. Local HTTP traffic is unencrypted.
5. Scan the QR code or type the **current** address in the browser, including the port, for example `http://192.168.1.50:8090/`. Enter the console PIN if prompted. Tap **Iniciar** if playback hasn’t started. Only pair trusted browsers because they can remember access.

## A small Android tablet

Start in landscape. Tap the gear → **Imagem → Qualidade da imagem → Leve** for a slower connection. This halves each image dimension and caps the stream at 30 fps. It affects **all viewers**, so check with the owner first. For less traffic try **Ajuste fino → FPS máximo → 15**. Return to **Padrão** if small text is hard to read. These are starting points, not measured Android performance.

## If the screen stops

- **Page won’t open** — Check the adapter, Wi-Fi and QR address. Make sure the browser uses HTTP and the router lets devices communicate.
- **Nova tentativa** — The viewer retries automatically. Tap **Reconectar** to try immediately. If the IP changed, open the new address from the console menu.
- **Parar** pauses this viewer. Close the tab when done and turn off sharing on the handheld. Review **Aparelhos** for connected devices. **Trocar o PIN** requires devices to pair again.

See GUIA.pdf for the original illustrated Portuguese guide.
