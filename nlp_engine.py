import spacy
import json
from spacy.matcher import PhraseMatcher

# 1. Load the spaCy English NLP model
# Note: Ensure you have run 'python -m spacy download en_core_web_sm'
nlp = spacy.load("en_core_web_sm")

# 2. The Data Structure (Based on your provided reference)
ELECTION_DB = [
    {"party_id": "dmk", "name": "Dravida Munnetra Kazhagam", "keywords": ["dmk", "rising sun", "stalin", "dravidian", "udhayanidhi"], "founder": "Mr. C. N. Annadurai", "current_leader": "Mr. M. K. Stalin", "proposed_cm": "Mr. M. K. Stalin", "symbol": "Rising Sun", "slogan": "Dravidian Model of Governance"},
    {"party_id": "bjp", "name": "Bharatiya Janata Party - Tamil Nadu", "keywords": ["bjp", "lotus", "modi", "nainar nagendran", "annamalai", "saffron"], "founder": "Mr. Atal Bihari Vajpayee", "current_leader": "Mr. Nainar Nagendran", "proposed_cm": "TBD (Central Leadership)", "symbol": "Lotus", "slogan": "For a Change, For the Growth"},
    {"party_id": "congress", "name": "Indian National Congress - Tamil Nadu", "keywords": ["congress", "inc", "hand", "rahul gandhi", "selvaperunthagai", "alliance"], "founder": "Mr. Allan Octavian Hume", "current_leader": "Mr. K. Selvaperunthagai", "proposed_cm": "Alliance Choice (M. K. Stalin)", "symbol": "Hand", "slogan": "Unity in Diversity"},
    {"party_id": "tvk", "name": "Tamilaga Vettri Kazhagam", "keywords": ["tvk", "vijay", "thalapathy", "victory"], "founder": "Mr. Vijay", "current_leader": "Mr. Vijay", "proposed_cm": "Mr. Vijay", "symbol": "Whistle", "slogan": "All are equal by birth"},
    {"party_id": "aiadmk", "name": "All India Anna Dravida Munnetra Kazhagam", "keywords": ["aiadmk", "admk", "two leaves", "eps", "mgr", "jayalalithaa"], "founder": "Mr. M. G. Ramachandran", "current_leader": "Mr. Edappadi K. Palaniswami", "proposed_cm": "Mr. Edappadi K. Palaniswami", "symbol": "Two Leaves", "slogan": "Let's Protect People, Let's Redeem Tamil Nadu"},
    {"party_id": "ntk", "name": "Naam Tamilar Katchi", "keywords": ["ntk", "seeman", "tamil nationalism", "tiger"], "founder": "Mr. S. P. Adithanar", "current_leader": "Mr. Seeman", "proposed_cm": "Mr. Seeman", "symbol": "Mic", "slogan": "We are Tamils, Tamils are we"},
    {"party_id": "vck", "name": "Viduthalai Chiruthaigal Katchi", "keywords": ["vck", "thirumavalavan", "panther", "blue", "dalit"], "founder": "Mr. M. Malalchami", "current_leader": "Mr. Thol. Thirumavalavan", "proposed_cm": "Mr. Thol. Thirumavalavan", "symbol": "Pot", "slogan": "Belief in Equality, Power for the Oppressed"}
]

# 3. Intent Configuration
INTENT_MAP = {
    "founder": ["founder", "found", "create", "start", "establish", "origin"],
    "current_leader": ["leader", "head", "president", "lead", "current", "in charge"],
    "proposed_cm": ["cm", "chief minister", "candidate", "propose", "face"],
    "symbol": ["symbol", "logo", "sign", "represent", "mark", "icon"],
    "slogan": ["slogan", "motto", "quote", "saying", "aim"]
}

OUT_OF_DOMAIN = ["movie", "song", "food", "weather", "cricket", "actor", "pizza", "sport"]

# 4. Processing Engine
def process_query(user_text):
    doc = nlp(user_text.lower())
    
    # Check for Out-of-Domain topics
    for token in doc:
        if token.lemma_ in OUT_OF_DOMAIN:
            return "⚠️ Sorry, I am an Election Assistant. I don't have information on movies, food, or sports."

    # Identify the Party
    identified_party = None
    for party in ELECTION_DB:
        # Check against keywords and the full name
        if any(kw in user_text.lower() for kw in party["keywords"]) or party["name"].lower() in user_text.lower():
            identified_party = party
            break

    if not identified_party:
        return "🔍 I couldn't identify the party. Please mention a party like DMK, TVK, or BJP."

    # Identify the Intent
    requested_intents = []
    for token in doc:
        for intent, keywords in INTENT_MAP.items():
            if token.lemma_ in keywords or any(kw in user_text.lower() for kw in keywords if " " in kw):
                if intent not in requested_intents:
                    requested_intents.append(intent)

    if not requested_intents:
        return f"ℹ️ I see you're asking about **{identified_party['name']}**. What would you like to know? (Founder, CM Candidate, Symbol, etc.)"

    # Build Response
    res_parts = []
    if "founder" in requested_intents:
        res_parts.append(f"was founded by **{identified_party['founder']}**")
    if "current_leader" in requested_intents:
        res_parts.append(f"is led by **{identified_party['current_leader']}**")
    if "proposed_cm" in requested_intents:
        res_parts.append(f"has proposed **{identified_party['proposed_cm']}** as CM")
    if "symbol" in requested_intents:
        res_parts.append(f"uses the '**{identified_party['symbol']}**' symbol")
    if "slogan" in requested_intents:
        res_parts.append(f"follows the slogan '**{identified_party['slogan']}**'")

    # Joining the sentence naturally
    if len(res_parts) == 1:
        return f"The {identified_party['name']} {res_parts[0]}."
    else:
        return f"The {identified_party['name']} {', '.join(res_parts[:-1])}, and {res_parts[-1]}."

# 5. Interaction Loop
if __name__ == "__main__":
    print("-" * 50)
    print("🗳️  Tamil Nadu Election Bot (NLP Powered) Loaded")
    print("Ask about party founders, symbols, slogans, or CM candidates.")
    print("Type 'exit' to stop.")
    print("-" * 50)
    
    while True:
        query = input("\nUser: ")
        if query.lower() in ['exit', 'quit', 'bye']:
            print("Bot: Goodbye! Don't forget to vote!")
            break
        print(f"Bot: {process_query(query)}")