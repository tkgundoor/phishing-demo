"""Generate 60 YAML stubs for phishing types.

Safe: stubs are informational only and contain no exploit code.
"""
import os
import yaml

BASE_DIR = os.path.dirname(__file__)
TYPES_DIR = os.path.join(BASE_DIR, 'types')

TYPE_DESCRIPTIONS = {
    '01-Email-Phishing': 'A general email phishing attack that uses misleading content to steal credentials or deliver malware.',
    '02-Spear-Phishing': 'A targeted email attack that uses personal details to appear legitimate.',
    '03-Whaling': 'A targeted attack against executives and high-profile leaders.',
    '04-Business-Email-Compromise': 'A scam that impersonates business email accounts to authorize fraudulent payments.',
    '05-Clone-Phishing': 'A cloned legitimate message altered to deliver a malicious link or attachment.',
    '06-CEO-Fraud': 'An impersonation of a company leader requesting urgent financial action.',
    '07-Vendor-Email-Compromise': 'A compromised vendor account is used to send fraudulent invoices or payment requests.',
    '08-Email-Spoofing': 'The sender address is forged to make the message appear to come from a trusted source.',
    '09-Brand-Impersonation': 'The attacker pretends to be a known brand to trick users into entering credentials.',
    '10-Invoice-Phishing': 'A fake invoice is sent to trick recipients into paying a bogus bill.',
    '11-Payroll-Phishing': 'An attack targeting payroll or HR teams to alter direct deposit information.',
    '12-Attachment-Phishing': 'Malicious attachments are used to install malware or steal data.',
    '13-Link-URL-Phishing': 'Links lead victims to fake login pages or malicious downloads.',
    '14-Credential-Harvesting': 'A fake form or login page collects user credentials directly.',
    '15-Smishing': 'SMS phishing that uses text messages to trick users into clicking malicious links.',
    '16-Vishing': 'Voice phishing where attackers call victims to extract confidential information.',
    '17-Instant-Messaging-Phishing': 'Phishing delivered through chat apps and messaging platforms.',
    '18-Quishing': 'QR code phishing that redirects users to malicious content.',
    '19-QR-Invoice-Phishing': 'A malicious QR code is embedded in an invoice or payment request.',
    '20-Social-Media-Phishing': 'Fake social media communications are used to steal credentials or install malware.',
    '21-Search-Engine-Phishing': 'Malicious pages are optimized to appear in search results.',
    '22-Browser-Notification-Phishing': 'Fake browser notifications push victims to unsafe pages.',
    '23-Cloud-Document-Phishing': 'Fake cloud document alerts request login information or file access.',
    '24-Malvertising-Phishing': 'Malicious ads redirect users to phishing or malware sites.',
    '25-Collaboration-Platform-Phishing': 'Phishing targeting apps like Slack, Teams, and Discord.',
    '26-Angler-Phishing': 'Attackers pose as customer support on social platforms.',
    '27-Evil-Twin-WiFi': 'A rogue Wi-Fi network impersonates a trusted hotspot.',
    '28-Captive-Portal-Phishing': 'A fake Wi-Fi login page captures credentials as users connect.',
    '29-DNS-Phishing': 'DNS records are manipulated to send users to malicious sites.',
    '30-Pharming': 'Users are redirected to fake websites even if the URL is correct.',
    '31-Browser-in-the-Browser': 'A fake browser window is displayed inside a real browser tab.',
    '32-OAuth-Phishing': 'A malicious app or page abuses OAuth authorization flows.',
    '33-Tabnabbing': 'An inactive browser tab changes to a phishing page to steal credentials.',
    '34-Pop-up-Phishing': 'Deceptive pop-ups ask users to enter sensitive data.',
    '35-Homograph-Phishing': 'Lookalike domains use similar Unicode characters.',
    '36-Typosquatting-Phishing': 'Attackers register misspelled domains to trick users.',
    '37-HTTPS-Phishing': 'Malicious sites use HTTPS to appear trustworthy.',
    '38-Browser-Extension-Phishing': 'A malicious extension steals data or injects phishing content.',
    '39-Fake-Software-Update': 'A bogus update prompt installs malware.',
    '40-Fake-Antivirus-Scareware': 'A fake security alert pressures users to download malware.',
    '41-Watering-Hole': 'A frequently visited site is compromised to deliver phishing content.',
    '42-MFA-Phishing': 'Attackers target multi-factor authentication workflows.',
    '43-Session-Hijacking': 'Active sessions are stolen to impersonate users.',
    '44-EvilProxy-Reverse-Proxy': 'A proxy intercepts credentials and forwards traffic in real time.',
    '45-Adversary-in-the-Middle': 'A man-in-the-middle captures communication and phishes data.',
    '46-MFA-Fatigue-Push-Bombing': 'Repeated MFA prompts exhaust users into approving access.',
    '47-Domain-Spoofing': 'The attacker creates a domain very similar to the legitimate one.',
    '48-Tech-Support-Phishing': 'Fake support calls or emails coerce victims into giving access.',
    '49-Deepfake-Phishing': 'AI-generated audio or video is used to impersonate trusted people.',
    '50-AI-Generated-Phishing': 'AI produces highly personalized phishing content automatically.',
    '51-File-Sharing-Phishing': 'Malicious shared files or links appear in collaboration tools.',
    '52-USB-Phishing-Baiting': 'A dropped USB device lures a user into connecting it.',
    '53-Calendar-Phishing': 'Fake calendar invites include malicious links or requests.',
    '54-IM-Bot-Phishing': 'Automated bots send phishing content via instant messaging.',
    '55-Cryptocurrency-Phishing': 'Attackers target crypto wallets and exchanges.',
    '56-Cloud-Service-Phishing': 'Phishing attacks target cloud service login portals.',
    '57-Banking-Phishing': 'Fake bank communications trick users into sharing credentials.',
    '58-Government-Phishing': 'Attackers impersonate government agencies or officials.',
    '59-Charity-Phishing': 'Fake charitable causes are used to solicit donations.',
    '60-Job-Recruitment-Phishing': 'Fraudulent job offers are used to collect personal data.',
    '61-Gift-Card-Phishing': 'Scammers ask for gift cards as payment or proof of purchase.',
}

DEFAULT_STEPS = [
    'Review the sender and message context.',
    'Inspect any links or attachments carefully.',
    'Verify urgent requests through a second channel.',
    'Report suspicious or unexpected requests to security.',
]

DEFAULT_INDICATORS = [
    'Urgent or threatening language.',
    'Generic greetings or poor grammar.',
    'Unexpected attachments or links.',
    'Sender address does not match the displayed name.',
]

DEFAULT_PREVENTION = [
    'Enable multi-factor authentication.',
    'Use email and web filtering.',
    'Train staff on phishing awareness.',
    'Verify unexpected requests directly with the sender.',
]


def main():
    os.makedirs(TYPES_DIR, exist_ok=True)
    for type_id, overview in TYPE_DESCRIPTIONS.items():
        fname = os.path.join(TYPES_DIR, f"{type_id}.yml")
        data = {
            'id': type_id,
            'name': type_id.replace('-', ' '),
            'overview': overview,
            'steps': DEFAULT_STEPS,
            'indicators': DEFAULT_INDICATORS,
            'prevention': DEFAULT_PREVENTION,
        }
        with open(fname, 'w', encoding='utf-8') as f:
            yaml.safe_dump(data, f, sort_keys=False)
    print(f"Generated {len(TYPE_DESCRIPTIONS)} stubs in: {TYPES_DIR}")


if __name__ == '__main__':
    main()
