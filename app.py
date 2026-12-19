from flask import Flask, render_template, jsonify

app = Flask(__name__)

HELPLINES = [
    {"name": "National Emergency Response", "number": "112", "category": "Emergency", "detail": "Police, fire and ambulance emergency response. Call when someone is in immediate danger.", "availability": "Pan-India emergency number", "priority": True},
    {"name": "Women Helpline", "number": "181", "category": "Women", "detail": "Support, information and referral for women facing violence or distress. Gujarat also uses 181 Abhayam.", "availability": "Check state availability; official WCD information notes an exception for West Bengal."},
    {"name": "Women Police Helpline", "number": "1091", "category": "Women", "detail": "Women-in-distress/police assistance number listed by government directories. Availability and routing can vary by state.", "availability": "State/UT availability may vary."},
    {"name": "Cyber Crime Helpline", "number": "1930", "category": "Cybercrime", "detail": "Report cyber financial fraud promptly. Also file a complaint through the National Cyber Crime Reporting Portal.", "availability": "India-wide cyber financial fraud helpline"},
    {"name": "Child Helpline", "number": "1098", "category": "Children", "detail": "Help for children in need of care and protection. Integrated with ERSS 112.", "availability": "India-wide child protection service"},
    {"name": "NALSA Free Legal Aid", "number": "15100", "category": "Legal Aid", "detail": "National Legal Services Authority legal aid helpline. Ask about eligibility and local legal services.", "availability": "National legal aid service"},
    {"name": "Tele-MANAS", "number": "14416", "category": "Mental Health", "detail": "Government tele-mental health support.", "availability": "National service"}
]

GUIDES = [
    {"id":"assault", "title":"After sexual assault", "tag":"Urgent support", "steps":[
        "Get to a safer place if you can. If there is immediate danger, call 112 or ask someone trusted to call.",
        "Seek medical care as soon as possible. Your health comes first; do not delay treatment to preserve evidence. A hospital can explain available care and documentation.",
        "If you feel able, preserve potential evidence: keep messages, call logs, screenshots and the clothing/items involved in a separate clean bag. Do not put yourself at risk to collect evidence.",
        "You can report to the police. Ask about recording your statement and support services. A Zero FIR can be registered irrespective of the police station's territorial jurisdiction; the case can later be transferred.",
        "Ask about a support person, One Stop Centre, counselling, legal aid and victim-support services. You do not have to navigate this alone."
    ], "note":"This is general information, not legal or medical advice. Procedures and services can vary. In an emergency, contact 112 and seek medical help."},
    {"id":"domestic", "title":"Domestic violence", "tag":"Women’s support", "steps":[
        "If you are in immediate danger, move to a safer place if possible and call 112.",
        "Contact 181 for women’s support and referral. In Gujarat, this is also known as 181 Abhayam.",
        "If safe, keep copies of important documents, relevant messages and records with a trusted person. Do not take steps that increase danger.",
        "Ask the Women Helpline or a One Stop Centre about medical care, counselling, temporary shelter, police assistance and legal support.",
        "You can seek advice from the District Legal Services Authority or call 15100 for legal aid information."
    ], "note":"Use a device and communication channel that the person causing harm cannot monitor, if possible."},
    {"id":"harassment", "title":"Public harassment or stalking", "tag":"Personal safety", "steps":[
        "Move towards a busy, well-lit place or a trusted person. Avoid confronting the person if that could increase risk.",
        "Call 112 if you are being followed, threatened or are in immediate danger.",
        "Tell someone you trust where you are. If safe, note dates, locations, descriptions and preserve messages or other evidence.",
        "Report the incident to the nearest police station or through the appropriate local police channel. Ask for an acknowledgement or complaint reference.",
        "If the harassment is sexual or gender-based, ask about the Women Helpline 181, a One Stop Centre and legal aid."
    ], "note":"Your safety is more important than collecting evidence. Do not put yourself at risk to record an incident."},
    {"id":"cyber", "title":"Cybercrime and online abuse", "tag":"Digital safety", "steps":[
        "For immediate physical danger, call 112. For cyber financial fraud, call 1930 as quickly as possible.",
        "Report cybercrime at cybercrime.gov.in. The portal handles cybercrime complaints, including crimes targeting women and children.",
        "Save screenshots, profile links, phone numbers, email headers, transaction IDs and dates. Do not edit original evidence if you can avoid it.",
        "Contact your bank/payment provider immediately if money or account access is involved. Ask them to block or flag the transaction/account.",
        "Change compromised passwords from a safe device, enable two-factor authentication and review active sessions. Do not pay blackmailers or share OTPs."
    ], "note":"Do not share OTPs, passwords or sensitive personal details with anyone claiming they can investigate or recover money for a fee."},
    {"id":"child", "title":"If a child is being abused or is unsafe", "tag":"Child protection", "steps":[
        "If the child is in immediate danger, call 112 and move them to a safe place if possible.",
        "Call Child Helpline 1098 for help and protection support.",
        "Listen calmly, reassure the child that they are not to blame, and avoid pressuring them with repeated questions.",
        "Preserve relevant messages or information if safe, and share concerns with the appropriate authorities or child-protection service.",
        "Do not publish the child's identity, photographs, address or identifying details online."
    ], "note":"If a child discloses abuse, prioritize safety and contact trained child-protection authorities. Do not attempt to investigate it yourself."}
]

@app.route("/")
def home():
    return render_template("index.html", helplines=HELPLINES, guides=GUIDES)

@app.route("/api/helplines")
def api_helplines():
    return jsonify(HELPLINES)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)