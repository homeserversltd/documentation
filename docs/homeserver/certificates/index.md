# Trust your HomeServer certificate

Your HomeServer keeps your household's web traffic private with HTTPS, even though its addresses live only on your home network. To help your devices recognize those local addresses, your HomeServer signs their certificates with its own household certificate. Think of it as a familiar signature: once a device trusts it, the device can recognize your HomeServer's services too.

Only install a household certificate you obtained from your own HomeServer on a network you trust. Trusting a certificate authority gives it power to identify sites to your device, so do not install one sent by a stranger.

## Download and install

1. Join your home network and open [https://home.arpa](https://home.arpa).
2. Enter Admin Mode, open the **Admin** tab, and choose **Install Certificate**.
3. In **Install**, choose your device under **This device**, then select **Download Certificate**. The dialog also shows steps for your device.
4. Install the downloaded certificate using the instructions for your device below. Repeat on each device that needs to trust your HomeServer.

!!! note "First visit"
    A new device may show a certificate warning before it trusts your HomeServer. Make sure you are on your own home network and have entered the address correctly before continuing to download your household certificate. Do not ignore a warning on an unfamiliar site.

=== "Windows"

    Open the downloaded certificate, choose **Install Certificate**, and use the certificate import wizard to place it in **Trusted Root Certification Authorities**. Restart your browser and return to your HomeServer.

=== "macOS"

    Open the downloaded certificate in **Keychain Access**. Add it to the System keychain, open the certificate, expand **Trust**, and set it to trust the certificate. Restart your browser.

=== "iOS"

    Download the certificate in Safari. Open **Settings**, install the downloaded profile, then open **General → About → Certificate Trust Settings** and enable full trust for your household certificate. Return to Safari.

=== "Android"

    Download the certificate, then open your device's security settings and find **Install a certificate** or **CA certificate**. Select the downloaded file and follow the prompts. Names vary by device. Some apps do not use certificates you install yourself, even when your browser does.

=== "Linux"

    On Debian or Ubuntu, save the downloaded PEM certificate as `root.crt` in your Downloads folder, then run:

    ```sh
    sudo cp ~/Downloads/root.crt /usr/local/share/ca-certificates/homeserver.crt
    sudo update-ca-certificates
    ```

    Restart your browser. Other Linux distributions have their own trust-store tools; use their documentation for the right steps.

=== "Firefox"

    Firefox may use its own certificate store. Open **Settings → Privacy & Security → Certificates → View Certificates → Authorities**, choose **Import**, and select the downloaded certificate. Allow it to identify websites when prompted.

=== "Chrome Secure DNS"

    If your browser still cannot find your local HomeServer addresses, check **Settings → Privacy and security → Security → Use secure DNS**. A DNS provider outside your home may not know your local addresses; choose a setting that uses your home network's DNS. This is a name-resolution issue, separate from trusting the certificate.

## Renew or troubleshoot

Your HomeServer normally renews its service certificates automatically. The **Renew Certificate** control is different: it replaces the household root certificate. Use it only when you intend to replace that root; your browser will disconnect and every device that trusted the old root will need the new certificate installed.

1. In the certificate dialog, open **Renew Certificate** and read the status and warning.
2. If you intend to replace the household certificate, confirm the renewal.
3. If disconnected, open a private browser window and return to `https://home.arpa` on your home network.
4. Download the new household certificate, install it on each device, and restart your browser.

If a warning remains, check that you installed the current household certificate in the store your browser uses and that the address is correct. Do not keep bypassing an unexpected warning; ask for help if the certificate or network is unfamiliar.

!!! note "For the assistant"
    Help the owner find **Admin → Install Certificate** and follow the device's trust prompts. Explain that service renewal is automatic, while root renewal disconnects the session and requires reinstalling trust on each device. Never initiate root renewal or change a device's trust store without the owner's explicit word.
