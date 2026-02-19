---
description: How to run the agent for real WhatsApp conversations
---

To test the agent with real messages, follow these exact steps:

### 1. Configure your Contacts
Open [contacts.json] and add the name and phone number of the person you want to test with.
> [!IMPORTANT]
> The phone number must be in **international format without the + sign** (e.g., `213623456789`).

### 2. Install Dependencies
Run this in your terminal to ensure you have the required web server libraries:
```powershell
pip install -r requirements.txt
```

### 3. Start the Webhook Server
Run the FastAPI server locally:
```powershell
python src/whatsapp/webhook.py
```
*The server will start on `http://0.0.0.0:8000`.*

### 4. Expose to the Internet
Since your computer is private, you need **ngrok** to let Meta send you messages.
1. download ngrok -> extract -> copy ngrok.exe -> paste it on the project folder
2. create account on ngrok to get TOKEN
3. Open a **new** terminal.
3. ./ngrok config add-authtoken PASTE_YOUR_TOKEN_HERE
4. Run: `.\ngrok http 8000`
5. Copy the **Forwarding URL** (it looks like `https://a1b2-c3d4.ngrok-free.app`).

### 5. Meta Dashboard Configuration
1. Go to your [Meta Developer Dashboard](https://developers.facebook.com/).
2. Select your App -> WhatsApp -> Configuration.
3. Click "Edit" on the Webhook section:
   - **Callback URL**: Paste your ngrok URL + `/webhook` (e.g., `https://...app/webhook`)
   - **Verify Token**: e.g., `family_care`
4. Click "Verify and Save".
5. **CRITICAL**: Click **Manage** and subscribe to the `messages` field.

### 6. Test it!
Send a message from the phone number you added in Step 1 to your WhatsApp Business number.
- You will see the incoming logs in your terminal.
- The AI will process the message and reply on the real WhatsApp app!