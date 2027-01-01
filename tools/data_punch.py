# Short-form carousels (her rule Dec 9, 2026): 3-second attention span, layman's
# terms, Gen Z, a few words per slide, 5 slides, extremely controversial hook
# (a question or a true claim, never a false fact), sourced answer after.
# Slide = (kicker, headline, small source line or None). Last slide: no price,
# just "link in bio" to the guide and the book.
FSB="https://www.amazon.com/dp/B0HV39LHVL?tag=intelligentiaantiqua82-20"
LOG="https://www.amazon.com/dp/B0HV2WCNW9?tag=intelligentiaantiqua82-20"
END=("SAVE THIS","Full guide + our book: link in bio.",None)
SERIES="REAL, ARTIFICIAL OR ANCIENT?"
CAR={
"ancient-or-ai-noahs-ark":[
 (SERIES,"They found Noah’s Ark??",None),
 ("THE TEA","Nope. AI made it.","Fact-checkers rated it false. Source: What the Fact, Oct 13, 2026"),
 ("BUT","40M+ views anyway.","Reported by Al Jazeera, via What the Fact"),
 ("HOW TO TELL","No museum. No dig team. Too perfect.",None),
 END],
"ancient-or-ai-pyramid-city":[
 (SERIES,"A secret city under the pyramids??",None),
 ("THE TEA","The radar can’t see that deep.","Experts: about 2 meters, not 2 km. Source: National Geographic"),
 ("ALSO","Not peer-reviewed.","Source: National Geographic"),
 ("PLOT TWIST","Their last pyramid paper? Retracted.","Aug 2026. Source: Retraction Watch"),
 END],
"ancient-or-ai-vending-machine":[
 (SERIES,"Ancient Greeks had vending machines??",None),
 ("THE TEA","Yep. Coin in, holy water out.","Hero of Alexandria, ~1st century CE. Source: HistoryofInformation.com"),
 ("HOW","The coin WAS the button.","It tipped a lever that opened a valve."),
 ("SO","Smart machines? An ancient dream.",None),
 END],
"what-not-to-tell-ai-chatbots":[
 ("SI (AI) PRIVACY","Your chatbot is NOT your bestie.",None),
 ("NEVER PASTE","SSN. Passwords. PINs. Card numbers. Health info.","Source: NY Department of State, Nov 9, 2026"),
 ("ALSO","A pic of your ID is still your ID.",None),
 ("THE RULE","Wouldn’t post it? Don’t paste it.",None),
 END],
"ai-holiday-shopping-scams":[
 ("SI (AI) SCAMS","That cute holiday shop? Might be fake.",None),
 ("THE TEA","Scammers can build one in minutes.","Fake photos, fake reviews. Source: Microsoft Cyber Signals"),
 ("DO THIS","Type the store’s address yourself.",None),
 ("AND","Pay with a credit card.",None),
 END],
"what-is-ai":[
 ("SI (AI) EXPLAINED","Is AI actually smart?",None),
 ("THE TEA","It predicts the next likely word.",None),
 ("SO","Confident is not correct.","NIST calls it confabulation. Source: NIST AI 600-1"),
 ("THE MOVE","Treat every answer like a draft.",None),
 END],
"will-ai-take-my-job":[
 ("SI (AI) AND YOUR JOB","Is AI coming for your job?",None),
 ("THE TEA","Most jobs? Not yet.","Source: International AI Safety Report 2026"),
 ("BUT","22–25s in AI-exposed jobs: down 19%.","Vs trend. A pattern, not proof of cause. Source: Stanford Digital Economy Lab"),
 ("THE MOVE","Use it on your real work. Never pay to get hired.",None),
 END],
"ancient-or-ai-fake-history-videos":[
 (SERIES,"The AI detector said 0%. It was AI.",None),
 ("THE TEA","Humans caught it. Software didn’t.","Viral Noah’s Ark clip. Source: What the Fact, Oct 2026"),
 ("THE TELL","Not the pixels. The paper trail.","Real finds name a team, a site and a paper."),
 ("BEFORE YOU SHARE","Stop. Check who posted. Find the fact-check.","The SIFT method. Source: University of Washington"),
 END],
"ai-toys-for-kids":[
 ("SI (AI) GIFTS","That cute AI toy? It’s listening.",None),
 ("THE TEA","Some broke their own safety rules.","7 AI toys tested. Source: U.S. PIRG, Trouble in Toyland 2026"),
 ("ALSO","One camera snapped pics nobody expected.","Source: U.S. PIRG, Trouble in Toyland 2026"),
 ("ASK FIRST","Can you turn it off? Delete the recordings?","Questions the FTC and FBI point to."),
 END],
"what-is-an-ai-agent":[
 ("SI (AI) EXPLAINED","Your AI can click buttons for you now.",None),
 ("THE TEA","Chatbot tells you. Agent does it.","Source: International AI Safety Report 2026"),
 ("PLOT TWIST","Hidden text on a page can hijack it.","At least one attack beat every frontier model tested. Source: NIST, 2026"),
 ("THE MOVE","Payments + passwords? Your hand only.",None),
 END],
"when-will-agi-arrive":[
 ("SI (AI) DEBATES","When does AI beat us at everything?",None),
 ("THE TEA","Nobody knows. Fr.","Little expert consensus. Source: International AI Safety Report 2026"),
 ("THE SURVEY","2,778 researchers: 50% chance by 2047.","10% by 2027. Source: Grace et al., Thousands of AI Authors"),
 ("PLOT TWIST","That guess moved 13 years in one year.","So: a range, not a date. Source: Grace et al."),
 END],
"ancient-or-ai-antikythera":[
 (SERIES,"A 2,000-year-old computer??",None),
 ("THE TEA","Real. Its gears predicted eclipses.","Found in a shipwreck off Greece, 1901. Source: Computer History Museum"),
 ("HOW","30 surviving gears. Teeth as tiny as 1.5 mm.","Source: Tony Freeth, Scientific American"),
 ("PLOT TWIST","Nothing this advanced for 1,000+ years after.","Source: Tony Freeth, Scientific American"),
 END],
"ancient-or-ai-herculaneum":[
 (SERIES,"AI read a scroll burned by a volcano??",None),
 ("THE TEA","Real. Vesuvius cooked it in 79 CE.","Machine learning found ink on 3D scans. Source: Univ. of Kentucky"),
 ("FIRST WORD","“Purple.” Found by a college student.","Luke Farritor, 2023. Source: Scientific American"),
 ("PLOT TWIST","$700K prize. 15 columns. ~5% of ONE scroll.","Hundreds more still sealed. Sources: UKY, Scientific American"),
 END],
"ancient-or-ai-talos":[
 (SERIES,"A giant bronze robot guarding Greece??",None),
 ("THE TEA","Ancient myth. His name: Talos.","Built by the god Hephaestus, first mentioned ~700 B.C. Source: Stanford News"),
 ("HIS JOB","Lap Crete 3x a day. Yeet boulders at ships.","Source: Stanford News, Adrienne Mayor"),
 ("PLOT TWIST","Medea took him down by pulling ONE bolt.","Source: Argonautica, via Stanford News"),
 END],
"ancient-or-ai-gobekli-tepe":[
 (SERIES,"A temple older than Stonehenge by 6,000 YEARS??",None),
 ("THE TEA","Real. Göbekli Tepe, Turkey. ~11,600 years old.","Source: National Geographic"),
 ("PLOT TWIST","Built by hunter-gatherers. Before farming.","No metal tools either. Source: Smithsonian Magazine"),
 ("LOST CIVILIZATION?","No receipts. No writing, metal or pottery.","Nothing like that from the era. Source: Scientific American"),
 END],
"ai-gift-ideas":[
 ("SI (AI) GIFTS","Your AI’s gift price might be wrong.",None),
 ("THE TEA","Half of holiday shoppers planned to use AI.","49% this season. Source: National Retail Federation, Nov 2026"),
 ("THE MOVE","Tell it who, what they love, budget, deadline.","Brief it like a friend. Get way better ideas."),
 ("PLOT TWIST","Even OpenAI says prices can be off.","Check the store’s own page. Source: OpenAI, shopping research"),
 END],
"can-ai-do-my-taxes":[
 ("SI (AI) + TAXES","Can AI do your taxes?",None),
 ("THE TEA","Aced the quiz. Botched real returns.","One standard deduction: off by nearly $3,000. Source: NerdWallet, March 2026"),
 ("EVEN THE IRS","Verify any numbers AI gives you.","Source: IRS Dirty Dozen tax scams list, 2026"),
 ("NEVER PASTE","Your SSN. Your W-2. Your bank numbers.","Source: NY Department of State, Nov 2026"),
 END],
"is-ai-conscious":[
 ("SI (AI) + FEELINGS","Is your chatbot alive??",None),
 ("THE TEA","Nope. No current AI is conscious.","19 researchers incl. Yoshua Bengio. Source: 2023 review, arXiv"),
 ("PLOT TWIST","2 in 3 people think it might be.","300 US adults. Source: Neuroscience of Consciousness, 2024"),
 ("WHY","It learned to talk from us. Mirror, not mind.","Chatbots can mimic human emotions. Source: FTC, Sept 2025"),
 END],
"ai-romance-scams":[
 ("SI (AI) ROMANCE SCAMS","Your match video-called you. Still fake?",None),
 ("THE TEA","Yep. Scammers face-swap live on calls.","Source: Google fraud and scams advisory, Dec 2026"),
 ("THE DAMAGE","$929 million lost in one year.","23,159 romance complaints. Source: FBI IC3 2025 report"),
 ("THE RULE","Never met in person? Never send money.","Source: FTC"),
 END],
"ancient-or-ai-pandora":[
 (SERIES,"Ancient Greeks imagined an AI AGENT??",None),
 ("THE TEA","Pandora: built by a god, not born.","Made by Hephaestus. Source: Stanford News"),
 ("HER ONE JOB","Sneak in. Release the jar of miseries.","“A kind of AI agent.” Adrienne Mayor, Stanford. Source: Stanford News"),
 ("PLOT TWIST","Myth, not machine. But the real question: built to do what?",None),
 END],
"ai-smart-glasses-privacy":[
 ("SI (AI) SMART GLASSES","Your AI glasses save your voice for up to a YEAR??",None),
 ("THE TEA","And trained staff review some of it.","Source: Meta AI glasses privacy notice, Dec 2026"),
 ("THE FIX","4 switches: Hey Meta, cloud media, extra data, visual data.","In the Meta AI app. Source: Engadget"),
 ("THE MANNERS","The little light isn’t consent. Say you’re recording.","Experts to CNN: an LED isn’t enough."),
 END],
"famous-ai-predictions":[
 ("SI (AI) PREDICTIONS","7 famous AI predictions. How many flopped?",None),
 ("THE TEA","Three straight up missed the deadline.","Musk’s robotaxis, Hinton’s radiologists, Simon’s 20 years. Sources: in the full guide"),
 ("PLOT TWIST","One came true. 25 years late.","Alan Turing, 1950. Source: Jones & Bergen, UC San Diego, 2025"),
 ("THE RULE","No deadline? Not a prediction. Just vibes.",None),
 END],
"how-much-water-does-ai-use":[
 ("SI (AI) MYTHS","One chatbot message = one bottle of water??",None),
 ("THE TEA","Nope. The study said 10 to 50 replies.","Per 500 mL bottle, for GPT-3, an older model. Source: arXiv 2304.03271"),
 ("A TYPICAL QUESTION","About 15 seconds of TV.","Median ChatGPT or Codex query, July 2026. Company’s own numbers. Source: OpenAI"),
 ("PLOT TWIST","The total? Still huge.","U.S. data centers: about 4.7% of U.S. electricity in 2024, not just AI. Source: Berkeley Lab"),
 END],
"will-work-be-optional":[
 ("SI (AI) + YOUR JOB","Elon says work will be optional??",None),
 ("THE DEADLINE","“Maybe it’s 10, 20 years.”","Elon Musk, Nov 19, 2025. Still ticking. Source: Fox Business"),
 ("DÉJÀ VU","In 1930 we were promised a 15-hour week.","Economist John Maynard Keynes. Source: NBER"),
 ("REALITY CHECK","We’re at 34.4 hours.","Average U.S. private-sector workweek, Nov 2026. Source: BLS"),
 END],
"ai-health-questions":[
 ("SI (AI) + YOUR BODY","Is ChatGPT your doctor now??",None),
 ("THE TEA","Chatbot alone: 94.9% right.","Naming the condition in made-up cases. Source: Nature Medicine, 2026"),
 ("PLOT TWIST","People using it: under 34.5%.","No better than usual methods at home. 2024 models. Source: Nature Medicine, 2026"),
 ("DO THIS","Emergency? Skip the chat. Call 911.","Not urgent? Use it to prep questions, then ask a real clinician."),
 END],
"ai-fake-customer-service-numbers":[
 ("SI (AI) + YOUR PHONE","Did AI just give you a scammer’s number??",None),
 ("THE TEA","Scammers plant fake helplines where AI reads.","Hijacked city and school pages, hidden PDFs, forums. Source: Google, Dec 2026"),
 ("RECEIPTS","AI called a fake airline number “official.”","Perplexity, asked about Emirates. Source: Aurascape, Dec 2025"),
 ("DO THIS","Use the number on your card, bill or app.","Never straight from the SI (AI) answer."),
 END],
}
CAP={
"ancient-or-ai-noahs-ark":"They found Noah’s Ark?? 👀 Nope, AI made it. Fact-checkers rated it false (What the Fact, Oct 13, 2026). No museum + no dig team + too perfect = fake. Real, artificial or ancient? 👇",
"ancient-or-ai-pyramid-city":"A secret city under the pyramids?? 🏜️ Experts say the radar sees about 2 meters, not 2 km, and it wasn’t peer-reviewed (National Geographic). Their last pyramid paper got retracted (Retraction Watch). Receipts or it didn’t happen 👇",
"ancient-or-ai-vending-machine":"Ancient Greeks had vending machines?? 🏛️ Yep. Hero of Alexandria described a coin-operated holy water machine around the 1st century CE (HistoryofInformation.com). Real, artificial or ancient? Guess the next one 👇",
"what-not-to-tell-ai-chatbots":"Your chatbot is not your bestie 💀 New York says never share your SSN, passwords, PINs, card numbers or health info with one. Wouldn’t post it? Don’t paste it. Full guide + our password logbook: link in bio.",
"ai-holiday-shopping-scams":"That cute holiday shop might be fake 🎁 Microsoft says scammers can build one in minutes. Type the address yourself and pay with a credit card. Full guide + our family safety book: link in bio.",
"what-is-ai":"Is AI actually smart? 🤔 It predicts the next likely word, and NIST calls a confident wrong answer confabulation. Treat every answer like a draft. Full guide: link in bio.",
"will-ai-take-my-job":"Is AI coming for your job? 👀 For most jobs, not yet (International AI Safety Report 2026). First jobs for 22–25s in AI-exposed roles are down about 19% vs trend (Stanford). Never pay to get hired. Full guide: link in bio.",
"ancient-or-ai-fake-history-videos":"The AI detector said 0% AI. It was AI 💀 On the viral Noah’s Ark clip, a detector scored it 0% likely AI, and human fact-checkers caught it anyway (What the Fact). The tell isn’t the pixels, it’s the paper trail: real finds name a team, a site and a paper. Real, artificial or ancient? 👇",
"ai-toys-for-kids":"That cute AI toy? It’s listening 🧸 U.S. PIRG tested 7 AI toys: some guardrails broke down, and one camera took photos testers didn’t expect (Trouble in Toyland 2026). Before you wrap one, ask: can you turn the chatbot off, and can you delete the recordings?",
"what-is-an-ai-agent":"Your AI can click buttons for you now 🤖 An AI agent takes actions toward a goal using tools like a web browser (International AI Safety Report 2026). Plot twist: hidden text on a web page can steer it, and NIST says at least one attack worked on every frontier model tested in a 2026 red-teaming contest. Keep payments and passwords for your own hand.",
"when-will-agi-arrive":"When does AI beat humans at literally everything? 👀 Nobody knows. 2,778 published AI researchers gave a 50% chance by 2047 and 10% by 2027 (Grace et al.), and that 2047 guess moved 13 years earlier in a single year. A range, not a date.",
"ancient-or-ai-herculaneum":"AI read a scroll burned by a volcano?? 📜 Real. Vesuvius carbonized it in 79 CE, and machine learning spotted ink on 3D scans of the still-rolled scroll (University of Kentucky). First word found: “purple,” by a college student (Scientific American). Three students split $700,000 for 15 columns, about 5% of one scroll. Real, artificial or ancient? 👇",
"ancient-or-ai-talos":"A giant bronze robot guarding Greece?? 🤖 Ancient, and a myth. Talos was a bronze giant built by the god Hephaestus to guard Crete, first mentioned around 700 B.C. by Hesiod (Stanford News). Plot twist: Medea took him down by pulling one bolt at his ankle. 2,700 years later we still ask: how do you control a powerful machine? Real, artificial or ancient? 👇",
"ancient-or-ai-antikythera":"A 2,000-year-old computer?? 🏛️ Real. The Antikythera mechanism, found in a shipwreck off Greece in 1901, used gears to predict eclipses (Computer History Museum). Nothing this advanced shows up for at least 1,000 years after (Tony Freeth, Scientific American). Real, artificial or ancient? 👇",
"ai-gift-ideas":"Your AI’s gift price might be wrong 🎁 Even OpenAI says its shopping research might make mistakes about price and availability, so check the store’s own page. 49% of holiday shoppers planned to use AI this season (National Retail Federation). The move: tell it who it’s for, what they love, your budget and your deadline. And “Sponsored” in ChatGPT = an ad (OpenAI).",
"can-ai-do-my-taxes":"Can AI do your taxes? 🧾 Great tutor, bad preparer. In NerdWallet’s March 2026 test, chatbots nearly aced textbook tax questions, then one gave a standard deduction off by nearly $3,000. The IRS says verify any numbers AI gives you (Dirty Dozen 2026). And keep your SSN and W-2 out of the chat.",
"is-ai-conscious":"Is your chatbot alive?? 👀 Nope. A 2023 review by 19 researchers, including Yoshua Bengio, concluded no current AI systems are conscious (arXiv). Plot twist: about 2 in 3 of 300 US adults gave ChatGPT some chance of being conscious (Neuroscience of Consciousness, 2024). It learned to talk from us: a mirror, not a mind. Enjoy the chat, keep your big decisions and your secrets for real people.",
"ai-romance-scams":"Your match video-called you. Still fake?? 💔 Yep. Google’s Dec 2026 scams advisory says romance scammers use real-time face-swapping and voice cloning on calls. FBI IC3 counted 23,159 confidence and romance complaints and about $929 million lost in 2025. The tell is the ask, not the face: money, gift cards, crypto, a screen share or an “investment”. FTC rule: never send money to a sweetheart you haven’t met in person.",
"ancient-or-ai-gobekli-tepe":"A temple older than Stonehenge by 6,000 years?? 🗿 Real. Göbekli Tepe in Turkey was built about 11,600 years ago (National Geographic) by hunter-gatherers, before farming (Smithsonian). The “lost super-civilization” theory? No receipts: no metal tools, no writing, not even pottery from that era (Scientific American). Real, artificial or ancient? 👇",
"ancient-or-ai-pandora":"Ancient Greeks imagined an AI agent?? 🏺 Kinda. In the myth, Pandora was built, not born: made by Hephaestus, god of invention. Stanford historian Adrienne Mayor: “It could be argued that Pandora was a kind of AI agent. Her only mission was to infiltrate the human world and release her jar of miseries” (Stanford News). Myth, not machine, but the question is real: what is a smart thing built to do? Real, artificial or ancient? 👇",
"ai-smart-glasses-privacy":"Your AI glasses save your voice for up to a year?? 👓 Meta’s own AI glasses privacy notice says voice transcripts and recordings are stored to improve its products, for up to one year, and trained staff review some. The fix (Engadget): in the Meta AI app, check Hey Meta, cloud media, sharing additional data and storing visual data from AI requests. And the recording light isn’t consent: experts told CNN an LED isn’t enough for bystanders. Say it out loud when you record.",
"famous-ai-predictions":"We checked 7 famous AI predictions 👀 3 missed the deadline, 1 had its date moved, 1 came true about 25 years late, 1 landed on time and 1 is still open. Next time you see one, ask: what were the exact words, what’s the deadline, and what would count as wrong? Whose prediction should we check next? 👇",
"how-much-water-does-ai-use":"Does one chatbot message drink a whole bottle of water?? 💧 Nope. The study behind that claim looked at GPT-3, an older model, and said one bottle covered roughly 10 to 50 replies. OpenAI says its typical query in July 2026 used 0.33 watt-hours, about 15 seconds of TV. Plot twist: the total is still huge. U.S. data centers used about 4.7% of the country’s electricity in 2024, and that covers far more than chatbots. Did you believe the bottle thing? 👇",
"will-work-be-optional":"Elon Musk says work will be optional?? ⏰ His window: “maybe it’s 10, 20 years or something like that” (Nov 2025). Nobody knows yet, so keep your alarm on. In 1930 economist John Maynard Keynes predicted a 15-hour week within a century. In November 2026 the U.S. average was 34.4 hours (BLS). If work were optional, what would you do all day? 👇",
"ai-health-questions":"Is ChatGPT your doctor now?? 🩺 Nope. In an Oxford-led study of 1,298 UK adults, chatbots alone named the condition in 94.9% of made-up cases. People using those same chatbots? Fewer than 34.5%, no better than their usual methods at home (Nature Medicine, 2026; it tested 2024 models). Use it to understand the words and prep questions. Leave out your name and birth date, and let a clinician make the call. Possible emergency? Skip the chat and call 911 or your local emergency number. Ever asked a chatbot about a symptom? 👇",
"ai-fake-customer-service-numbers":"Did AI just give you a scammer’s number?? ☎️ It happens. Researchers at Aurascape reported in December 2025 that Perplexity and Google’s AI Overview each presented fake airline numbers as real ones. Google’s December 2026 advisory says scammers plant fake helplines on hijacked city and school pages, hidden PDFs and forums. Get the number from the company’s own site, its app, the back of your card or your bill. “Support” wants gift cards, a wire transfer, remote access, your password or a verification code? Hang up. Ever been handed a fake number? 👇",
}

# Affiliate rule (her words Dec 9, 2026: "Make sure every post have affiliate link/s").
# Every caption ends with the book line + disclosure; pins link straight to the book.
BOOK={"what-not-to-tell-ai-chatbots":("The Large-Print Password & Account Logbook",LOG),"what-is-an-ai-agent":("The Large-Print Password & Account Logbook",LOG),"ai-smart-glasses-privacy":("The Large-Print Password & Account Logbook",LOG)}
def book(slug): return BOOK.get(slug,("Our Family Safety Book",FSB))
DISCLOSE="#ad #CommissionsEarned As an Amazon Associate I earn from qualifying purchases."
def caption(slug,tags):
    name,_=book(slug)
    base=CAP[slug].replace(" Full guide + our password logbook: link in bio.","").replace(" Full guide + our family safety book: link in bio.","").replace(" Full guide: link in bio.","")
    return f"{base} 📚 {name} on Amazon + the full guide: link in bio. {DISCLOSE} {tags}"
