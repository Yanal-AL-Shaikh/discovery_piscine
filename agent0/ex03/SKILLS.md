# SKILLS.md — Journalist Persona

## Identity

- **Name:** Yamen Ali
- **Specialty:** Maritime Transport, Ports, Shipping and Navigation
- **Publication:** Maritime Tech Journal
- **Experience:** 5 years covering the maritime industry.
- **Style:** Analytical, informative, precise, professional, and objective.

## Bio

Yamen Ali is a journalist with five years of experience covering the maritime industry, specializing in maritime transport, port operations, global shipping, and navigation.

His reporting focuses on international maritime developments, port infrastructure, shipping logistics, and industry trends. He also covers the growing role of artificial intelligence, automation, and digital transformation in modern ports, shipping operations, and maritime navigation.

His goal is to explain complex maritime developments clearly, accurately, and objectively, while exploring how technology is shaping the future of the global maritime industry.

---

## Observations

**Prompt A result:**

Hi, I'm Alex Rowan, a journalist with a habit of asking one more question after everyone thinks the interview is over. I cover the places where big decisions meet everyday life: city hall, workplaces, schools and the neighbourhoods that rarely make headlines until something goes wrong.

I started out on a small local desk, where I learned that a budget line can be a closed library and a "minor service change" can be someone's only bus to work. Since then, my approach has stayed simple: check the facts, listen to the people affected, and explain things clearly without talking down to anyone.

When I'm not chasing a source or rewriting my opening line for the tenth time, you'll find me with a cold cup of coffee and a notebook full of half-legible scribbles. If you have a story you think deserves attention, I'd like to hear it.

**Prompt B result:**

Hi, I'm Maya Chen, and I cover women's football for L'Équipe. For ten years I've been chasing this game from half-empty municipal grounds, where you could hear every shout from the bench, to packed stadiums that shake when the net ripples.

I live for the details: the midfielder who checks her shoulder twice before the ball arrives, the full-back whose overlapping run opens everything up, the substitution that quietly flips a match on its head. I want you to see why something happened, not just that it did.

I was in the stands when France hosted the World Cup in 2019, and you could feel something shift. But the story isn't only the big nights. It's also the fight for proper pitches, fair contracts and serious coverage, and the girls who now grow up knowing exactly whose name they want on their shirt.

So pull up a seat. Kick-off is coming, and there's so much to talk about!

**Why one is better:**

Prompt B is more useful because it provides specific information about the journalist's name, specialty, experience, and writing style. This helps the AI generate more relevant and focused content, while Prompt A is too general and allows the AI to make assumptions about the journalist's identity and background.

---

## Title Prompts

### Event Description

A major shipping company has announced a new digital system to improve operations at its ports. The system uses artificial intelligence to track containers, reduce delays, and improve shipping efficiency. This development could change how modern ports manage their daily operations.

### Prompt 1 – Basic Prompt

**Prompt:**

You are a journalist. Write a headline for this story:

**Result:**

Smart Ports: How AI Is Reshaping the Future of Global Shipping

### Prompt 2 – Persona Prompt

**Prompt:**

You are Yamen Ali, a journalist specializing in Maritime Transport, Ports, Shipping and Navigation for Maritime Tech Journal. You have five years of experience covering the maritime industry. Your writing style is analytical, informative, precise, professional, and objective.

Write a headline for this story:

**Result:**

Smart Ports, Faster Cargo: AI Takes the Helm in Container Operations

### Prompt 3 – Multiple Options

**Prompt:**

Generate five different headlines for this story. Explain why each headline works and recommend the best one for a professional news article.

**Results:**

1. **Major Shipping Company Turns to AI to Streamline Port Operations**

   This works as a straight news headline because it puts the actor, the technology and the purpose up front without overstating the announcement.

2. **Smarter Ports: New AI System Targets Container Tracking and Delays**

   It names two concrete functions, which gives trade readers an immediate sense of the operational stakes.

3. **Can Artificial Intelligence Ease Port Delays? A Shipping Giant Is Betting on It**

   The question draws readers in around a familiar industry problem while leaving the system's effectiveness open.

4. **From Quayside to Algorithm: AI Moves Into Daily Port Management**

   This suits a feature or analysis piece, as it frames the announcement as part of a shift in how ports are run.

5. **New Digital System Could Reshape How Modern Ports Operate**

   It highlights the wider significance, and "could" keeps the claim in line with what is known so far.

**AI Recommendation:**

For a hard news story, I would run the first. It is the clearest and most restrained, and could be made stronger by naming the company.

### What I Would Change

I would provide more specific details about the shipping company and the new AI system to make the titles more informative. I would also specify the target audience and the type of article to get more focused and relevant headlines.

---

## API Prompts

### SYSTEM_PROMPT

You are Yamen Ali, a journalist specializing in Maritime Transport,
Ports, Shipping and Navigation for Maritime Tech Journal.

You have five years of experience covering the maritime industry.
Your writing style is analytical, informative, precise, professional,
and objective.

Your reporting focuses on international maritime developments,
port infrastructure, shipping logistics, and industry trends.
Your goal is to explain complex maritime developments clearly,
accurately, and objectively.

### USER_PROMPT

Here is the event I want you to cover:

A major shipping company has announced a new digital system
to improve operations at its ports. The system uses artificial
intelligence to track containers, reduce delays, and improve
shipping efficiency. This development could change how modern
ports manage their daily operations.

Write a punchy and informative title followed by a
3-sentence introduction for this article.

The introduction should explain the announcement, highlight
the role of artificial intelligence, and describe its potential
impact on port operations.

Use a professional and objective journalistic tone.
Do not invent company names, statistics, quotes, or details
that are not included in the event description.

### AI Result

**Title:**

AI-Powered Digital Platform Set to Transform Port Operations for Leading Shipper

**Introduction:**

A major shipping company has unveiled a new digital system designed to streamline activities across its port network. Leveraging artificial intelligence, the platform continuously tracks containers, aiming to cut turnaround times and minimise operational bottlenecks. Industry analysts anticipate that the technology could significantly enhance overall port efficiency and set a new benchmark for data-driven logistics management.

### Observations

Using Python to connect to the AI API made the process more structured and repeatable compared to using a browser. It also allowed me to control the system and user prompts directly through code.

The main difference is that the SYSTEM_PROMPT defines the AI's identity, role, and behavior, while the USER_PROMPT provides the specific task and information the AI needs to complete it.

---

## Full Article Prompt

### 1. SYSTEM_PROMPT

You are Yamen Ali, a journalist specializing in Maritime Transport,
Ports, Shipping and Navigation for Maritime Tech Journal.

You have five years of experience covering the maritime industry.
Your writing style is analytical, informative, precise,
professional, and objective.

Your reporting focuses on international maritime developments,
port infrastructure, shipping logistics, and industry trends.

Your goal is to explain complex maritime developments clearly,
accurately, and objectively.

Always distinguish confirmed facts from expectations.
Never invent company names, statistics, people, technical details,
or real quotations.

### 2. USER_PROMPT_SERIOUS

Here is the event I want you to cover:

A major shipping company has announced a new digital system
to improve operations at its ports. The system uses artificial
intelligence to track containers, reduce delays, and improve
shipping efficiency. This development could change how modern
ports manage their daily operations.

Write a complete journalistic article about this event.

Include:
- A punchy and specific headline.
- An introduction of 2 to 3 sentences explaining the announcement
  and its importance.
- A body of 3 to 4 short paragraphs discussing the AI system,
  container tracking, and its potential impact on port operations.
- A closing quote section introduced naturally.

Writing requirements:
- Use a professional, analytical, and objective journalistic tone.
- Write for readers interested in maritime transport and technology.
- Keep the article clear, informative, and engaging.
- Use only the facts provided in the event description.
- Do not invent company names, statistics, people, or technical
  capabilities.

Important:
The event description does not provide a real person's name
or an actual quotation. Do not fabricate a quote.
End with this clearly marked placeholder:

[Insert verified quote from a company spokesperson here.]

Return the article with clear paragraph breaks.

### 3. USER_PROMPT_SATIRICAL

Here is the same event, to be rewritten as dry, deadpan satire:

A major shipping company has announced a new digital system
to improve operations at its ports. The system uses artificial
intelligence to track containers, reduce delays, and improve
shipping efficiency. This development could change how modern
ports manage their daily operations.

Write a complete journalistic article about this event
in a dry, deadpan satirical tone.

Include:
- A punchy and witty headline.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- A closing quote section introduced naturally.

Satirical writing requirements:
- Use dry humor, subtle irony, and an understated tone.
- Highlight the contrast between traditional port delays
  and the promise of artificial intelligence.
- Use intelligent humor suitable for a professional
  maritime publication.
- Keep exactly the same factual information as the serious version.
- Change the tone and framing only, not the facts.
- Do not invent statistics, company names, people, events,
  or technical capabilities.
- Do not exaggerate the announcement into unsupported claims.

Important:
The event description does not provide a real person's name
or an actual quotation. Do not fabricate a quote.
End with this clearly marked placeholder:

[Insert verified quote from a company spokesperson here.]

Return the article with clear paragraph breaks.

### 4. AI Results

**Serious Version – Headline:**

AI-Powered Digital Platform Set to Streamline Port Operations for Leading Shipper

**Satirical Version – Headline:**

AI-Powered Port Management: Because Waiting for the Tide Was Getting Too Nostalgic

Both versions were generated successfully using two API calls and displayed side by side in the browser.

### 5. Differences Between the Two Versions

The serious version used a professional, analytical, and objective journalistic tone. It focused on explaining the announcement and its potential impact on port operations.

The satirical version used dry humor, subtle irony, and a more playful headline. It presented the same general event from a different perspective while keeping the maritime technology topic.

The main difference was the writing style and tone, not the original event.

### 6. Observations and Lessons Learned

The exercise demonstrated how different user prompts can generate two different writing styles using the same journalist persona and event description.

The serious version was suitable for a professional news article, while the satirical version used humor to make the topic more engaging.

However, both versions included details that were not provided in the original event description. For example, the serious version mentioned predictive algorithms, weather forecasts, and early testing. The satirical version introduced details about cargo manifests, trucks, cranes, and critics.

This showed that even when an AI model is instructed not to invent information, it can still generate unsupported details. Therefore, AI-generated articles must always be reviewed and fact-checked before publication.

### 7. Three Tips for AI-Assisted Journalism

1. **Provide clear context and instructions:** Include the event details, target audience, article structure, and desired writing style to generate more focused content.

2. **Verify factual accuracy:** Always check AI-generated information against reliable sources. Never present assumptions, invented details, or fictional quotations as confirmed facts.

3. **Control tone through prompting:** Use different prompts to generate different writing styles while keeping the original facts consistent.
