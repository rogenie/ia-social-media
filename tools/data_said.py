# "They Said It" series (Dec 22, 2026): famous SI (AI) predictions, with receipts.
# Her words: "do cited predictions by famous people like this" + "make it a little succinct".
# 4 slides: 1 claim (8 words max), 2 the real quote, 3 verdict stamp, 4 vote.
# Every quote was traced to the source in `src`. Never paraphrase inside quote marks.
# Verdicts: CALLED IT / MISSED (deadline passed) / DATE MOVED / LATE, BUT RIGHT / TICKING (deadline ahead).
DISCLOSE="#ad #CommissionsEarned As an Amazon Associate I earn from qualifying purchases."
A="https://intelligentiaantiqua.com/articles/"
PACKS={
"said-musk-smarter":dict(who="ELON MUSK",year="2024",claim="AI beats any human by 2025.",
 quote="“AI will probably be smarter than any single human next year.”",qsrc="Elon Musk on X, March 2024",
 verdict="DATE MOVED",why="January 2026, his new date: “by the end of this year.”",vsrc="Davos. Source: World Economic Forum",
 vote="Is it smarter than you yet?",guide=A+"when-will-agi-arrive/",
 cap="Elon said 2025. Then he said 2026. 👀 In November he posted that super intelligence “has arrived.” Smarter than you yet? Vote 👇",
 tags="#ElonMusk #AIpredictions #SuperIntelligence #AInews #TheySaidIt",
 src=["https://www.foxbusiness.com/media/elon-musk-predicts-ai-will-likely-smarter-all-humans-combined-2029","https://www.weforum.org/stories/2026/01/elon-musk-technology-abundant-future-davos-2026","https://elonmuskarchive.org/posts/2124464633490850164"]),
"said-hinton-radiologists":dict(who="THE GODFATHER OF AI",year="2016",claim="Stop training radiologists. AI wins in 5 years.",
 quote="“People should stop training radiologists now.”",qsrc="Geoffrey Hinton, 2016. Source: Radiology Business",
 verdict="MISSED",why="Ten years later, the U.S. has about 10% more radiologists.",vsrc="Source: Fortune, May 2026",
 vote="Would you let AI read your X-ray?",guide=A+"will-ai-take-my-job/",
 cap="Even a Nobel winner can miss 🩻 Geoffrey Hinton now says the prediction was flawed, though he says AI can read scans about as well as radiologists. AI reading your X-ray: yes or no? 👇",
 tags="#GeoffreyHinton #AIpredictions #radiology #AIjobs #TheySaidIt",
 src=["https://radiologybusiness.com/topics/artificial-intelligence/godfather-ai-walks-back-viral-claims-ai-will-replace-radiologists","https://fortune.com/2026/05/04/godfather-of-ai-geoffrey-hinton-radiologists-future-of-work-tech-ai-job-anxiety/"]),
"said-gates-jobs":dict(who="BILL GATES",year="2026",claim="AI hits office jobs within 2 years.",
 quote="“I’m extremely concerned about the labor market effects… within the next two years in the white-collar space.”",qsrc="Bill Gates to The Atlantic, August 2026. Source: Benzinga",
 verdict="TICKING",why="His window for office work closes in August 2028.",vsrc="He gave it two years.",
 vote="Is your job safe?",guide=A+"will-ai-take-my-job/",
 cap="Bill Gates says AI could shake up office jobs within two years ⏳ That window closes in August 2028. We’ll be back to check. Is your job safe? 👇",
 tags="#BillGates #AIjobs #AIpredictions #futureofwork #TheySaidIt",
 src=["https://finance.yahoo.com/technology/ai/articles/bill-gates-says-am-extremely-120057189.html"]),
"said-musk-robotaxi":dict(who="ELON MUSK",year="2019",claim="A million robotaxis by next year.",
 quote="“Next year for sure, we’ll have over a million robotaxis on the road.”",qsrc="Elon Musk, April 2019. Source: TechCrunch",
 verdict="MISSED",why="Tesla robotaxis spotted by December 2026: 1,374.",vsrc="Source: Robotaxi Tracker, via Robotaxi Report",
 vote="Would you ride in one?",guide=A+"famous-ai-predictions/",
 cap="“Next year for sure” 🚕 That was 2019. Trackers have spotted 1,374 Tesla robotaxis as of Dec 21, 2026. Would you ride in one? 👇",
 tags="#ElonMusk #robotaxi #Tesla #AIpredictions #TheySaidIt",
 src=["https://techcrunch.com/2019/04/22/tesla-plans-to-launch-a-robotaxi-network-in-2020/amp","https://robotaxireport.com/data/how-many-robotaxis-are-on-the-road/"]),
"said-altman-insights":dict(who="SAM ALTMAN",year="2025",claim="In 2026, AI finds brand-new ideas.",
 quote="“2026 will likely see the arrival of systems that can figure out novel insights.”",qsrc="Sam Altman’s blog, June 2025",
 verdict="CALLED IT",why="November 2026: a human + AI team proved a famous math puzzle.",vsrc="The Riemann hypothesis. Source: Science News Explores",
 vote="What should AI solve next?",guide=A+"famous-ai-predictions/",
 cap="Sam Altman called this one 🎯 In November 2026 a mathematician at Anthropic, working with its AI, Claude, posted a proof of the Riemann hypothesis, and proof-checkers backed it. What should AI solve next? 👇",
 tags="#SamAltman #AIpredictions #math #SuperIntelligence #TheySaidIt",
 src=["https://blog.samaltman.com/the-gentle-singularity","https://www.snexplores.org/article/ai-solved-riemann-proof-math-mystery"]),
"said-simon-any-job":dict(who="A NOBEL WINNER",year="1960",claim="Machines do ANY job in 20 years.",
 quote="“Machines will be capable, within twenty years, of doing any work that a man can do.”",qsrc="Herbert A. Simon, 1960. Source: Quote Investigator",
 verdict="MISSED",why="His deadline was 1980. You still had to go to work.",vsrc="Experts still can’t agree on a date.",
 vote="Which job goes last?",guide=A+"famous-ai-predictions/",
 cap="This prediction is older than your parents’ couch 🛋️ Herbert Simon wrote it in 1960. The deadline was 1980. Which job goes last? 👇",
 tags="#AIhistory #AIpredictions #futureofwork #AIjobs #TheySaidIt",
 src=["https://quoteinvestigator.com/2020/11/11/ai-can-do/"]),
"said-turing-chat":dict(who="ALAN TURING",year="1950",claim="By 2000, a computer fools you in chat.",
 quote="“I believe that in about fifty years’ time it will be possible…”",qsrc="Alan Turing, 1950, on computers passing for human in a 5-minute chat",
 verdict="LATE, BUT RIGHT",why="2025: people picked the AI as the human 73% of the time.",vsrc="GPT-4.5, 5-minute chats. Source: Jones & Bergen, UC San Diego",
 vote="Could you spot the bot?",guide=A+"famous-ai-predictions/",
 cap="He called it 75 years early 🤯 Alan Turing said computers would pass for human in a 5-minute chat by about 2000. It took until 2025. Could you spot the bot? 👇",
 tags="#AlanTuring #TuringTest #AIpredictions #AIhistory #TheySaidIt",
 src=["https://courses.csail.mit.edu/6.803/pdf/turing.pdf","https://arxiv.org/html/2503.23674v1"]),
}
def caption(slug):
    p=PACKS[slug]
    return f"{p['cap']} 📚 Our Family Safety Book on Amazon + the full guide: link in bio. {DISCLOSE} {p['tags']}"
