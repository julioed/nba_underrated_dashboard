# NBA Underrated Players Analytics Platform
## A Learning-First Project Plan

---

## Project Vision

Build a data analytics platform that identifies underrated NBA players based on performance vs salary, evolving over time to incorporate AI predictions and eventually film/play analysis.

**Core question driving the project:** *"Which NBA players deliver the most value relative to their contract, and can we predict which players will become underrated next season?"*

---

## Guiding Principles

1. **Learning over speed** — every choice should teach you something fundamental about being an engineer
2. **AI as a collaborator, not a crutch** — use AI to learn faster but understand what it produces
3. **Ship small, ship often** — every sprint ends with something that works
4. **Document as you build** — your future self in interviews will thank you
5. **One layer at a time** — don't add complexity until the previous layer is solid

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     PRESENTATION LAYER                       │
│  Web Dashboard — charts, player cards, predictions, video   │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────┐
│                      API LAYER                               │
│  REST endpoints — serves data to the dashboard              │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                      │
│  Underrated score calculator, predictions, AI integrations  │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────┐
│                       DATA LAYER                             │
│  Database — player stats, salaries, predictions, metadata   │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────┐
│                   DATA INGESTION LAYER                       │
│  Scripts that pull NBA stats, salary data, on schedule      │
└─────────────────────────────────────────────────────────────┘
```

### Why this architecture?

This layered design is called **separation of concerns** and it's the single most important architectural concept in software engineering. Each layer has one job:

- **Ingestion** doesn't know or care how data is displayed
- **Database** doesn't know what questions will be asked of it
- **Business logic** doesn't care where the data came from
- **API** doesn't care how the answers are calculated
- **Presentation** doesn't care where its data comes from

This means when you change one layer (like swapping databases later) the others don't break. This is exactly how senior engineers think.

### Tech Stack & Why

| Layer | Tool | Why this choice |
|---|---|---|
| Language | Python | Industry standard for data, gentle learning curve, massive ecosystem |
| Database | PostgreSQL | The most respected open-source database, real-world standard |
| Data Library | Pandas | The most important data tool in Python, used everywhere |
| API | FastAPI | Modern, fast, great documentation auto-generation |
| Frontend | Streamlit (early), React (later) | Streamlit lets you focus on data first, React when you're ready for real frontend |
| Visualization | Plotly | Interactive charts that look professional |
| AI/ML | scikit-learn → LLM APIs | Start with classic ML, add LLM features when you understand the basics |
| Hosting | Local first, then Railway/Render | Don't pay for hosting until you have something to host |
| Version Control | Git + GitHub | Non-negotiable, every engineer uses this |

---

## Sprint Plan Overview

The full project breaks into **4 phases over roughly 6 months** of part-time work (10-15 hours per week).

| Phase | Duration | Goal | Sprints |
|---|---|---|---|
| Phase 1: Foundation | 6 weeks | Pull, store, query NBA data | Sprints 1-3 |
| Phase 2: Analytics | 6 weeks | Calculate underrated scores, build dashboard | Sprints 4-6 |
| Phase 3: AI Integration | 6 weeks | Add predictions and LLM-powered insights | Sprints 7-9 |
| Phase 4: Advanced Features | 6 weeks | Video/film analysis, polish, deployment | Sprints 10-12 |

Each sprint is 2 weeks. Each sprint has clear deliverables and a checkpoint.

---

## Phase 1: Foundation (Weeks 1-6)

**Phase goal:** End with a working data pipeline that pulls real NBA data, stores it cleanly, and lets you query it. No fancy stuff yet.

### Sprint 1 (Weeks 1-2): Environment & First Data Pull

**Learning objectives:**
- Set up a professional Python development environment
- Understand what an API actually is and how to talk to one
- Write your first real Python code that does something useful
- Learn the basics of Git and GitHub

**Action items:**
1. Install Python, VS Code, Git
2. Create a GitHub account and repository for this project
3. Set up a virtual environment and learn what it does and why
4. Write a script that pulls one player's recent games from `nba_api` library
5. Print the results to your terminal in a readable format
6. Make your first Git commit and push to GitHub
7. Write a README explaining what your project does

**AI integration:**
- Use Claude/ChatGPT to explain every error you get
- **Don't** copy-paste code without understanding it — ask AI to explain line by line
- Practice prompting like *"Explain this concept assuming I'm a beginner: virtual environments"*

**Checkpoint:** You can run a Python script that fetches and prints LeBron James' last 10 games. Your code is on GitHub with a README.

**Engineering practices learned:**
- Virtual environments and dependency management
- Reading API documentation
- Git basics (init, add, commit, push)
- Writing a meaningful README

---

### Sprint 2 (Weeks 3-4): Database Setup & Data Storage

**Learning objectives:**
- Understand what a database is and why files aren't enough
- Learn basic SQL — the most universally useful technical skill
- Design your first database schema
- Connect Python to a database

**Action items:**
1. Install PostgreSQL locally and learn how to start/stop it
2. Design a schema with tables for: `players`, `games`, `player_game_stats`, `salaries`
3. Create the tables using SQL
4. Write Python code that pulls data and inserts it into your database
5. Pull stats for the top 50 NBA players for the current season
6. Pull salary data from a source like Basketball Reference or HoopsHype
7. Write a few SQL queries to explore your data

**AI integration:**
- Have Claude design your initial schema with you — discuss tradeoffs
- Ask AI to suggest 5 SQL queries you should be able to answer with your data
- Use AI to explain SQL concepts you don't understand

**Checkpoint:** You have a database with NBA player stats and salaries. You can write a SQL query that shows the top 20 scorers and their salaries.

**Engineering practices learned:**
- Database design and normalization basics
- SQL fundamentals
- Connecting code to databases
- Schema migrations (the basics)

---

### Sprint 3 (Weeks 5-6): Data Pipeline & Automation

**Learning objectives:**
- Understand what makes data pipelines reliable
- Handle errors gracefully (this is what separates juniors from seniors)
- Schedule code to run automatically
- Add basic logging so you know what's happening

**Action items:**
1. Refactor your pull scripts into reusable functions
2. Add error handling — what happens if the API is down?
3. Add logging so you can see what your code did and when
4. Create a script that updates your data daily
5. Set up a scheduled task to run it (cron on Mac/Linux, Task Scheduler on Windows)
6. Add a `data_quality_checks.py` script that verifies your data looks right
7. Document your pipeline architecture in a `docs/` folder

**AI integration:**
- Ask AI to review your code and suggest improvements
- Use AI to generate test data scenarios you should handle
- Get AI to help you write your first unit tests

**Checkpoint:** Your database updates automatically every day. You have logs showing this happening. You can answer the question *"What were last night's top performers?"* with a SQL query.

**Engineering practices learned:**
- Error handling and resilience
- Logging and observability
- Code organization and refactoring
- Basic testing
- Documentation

---

## Phase 2: Analytics (Weeks 7-12)

**Phase goal:** Define what "underrated" means mathematically and build a dashboard that shows your findings.

### Sprint 4 (Weeks 7-8): Defining "Underrated"

**Learning objectives:**
- Translate a fuzzy question into precise calculations
- Learn enough statistics to make defensible choices
- Understand the importance of multiple definitions

**Action items:**
1. Research advanced NBA stats (PER, Win Shares, VORP, BPM)
2. Define **at least 3 different "underrated" formulas**, for example:
   - Points per dollar of salary
   - Win Shares relative to position-average salary
   - Performance vs salary percentile rank
3. Write Python code that calculates each metric for every player
4. Store these calculations in a new `player_metrics` table
5. Write a document explaining each metric, its strengths, and its weaknesses
6. Create a "leaderboard" SQL query for each metric

**AI integration:**
- Discuss the merits of different metrics with AI as a thinking partner
- Have AI critique your formulas — what edge cases break them?
- Use AI to help validate your math on sample players

**Checkpoint:** You can produce a list of the top 20 most underrated players by 3 different definitions and explain why they differ.

**Engineering practices learned:**
- Translating requirements to specifications
- Statistical thinking
- Tradeoff analysis
- Clear technical writing

---

### Sprint 5 (Weeks 9-10): First Dashboard

**Learning objectives:**
- Build your first user interface
- Visualize data effectively
- Get comfortable with iterative UI development

**Action items:**
1. Install Streamlit
2. Build a dashboard with these views:
   - Top underrated players leaderboard (filterable by metric)
   - Individual player deep-dive page with charts
   - Salary vs performance scatter plot
3. Add filters: position, team, season, salary range
4. Use Plotly for interactive charts
5. Add a "compare two players" view
6. Style it so it doesn't look like garbage

**AI integration:**
- Use AI to suggest dashboard layouts and UX improvements
- Get AI feedback on your charts — are they clear?
- Have AI generate sample insights from your data you can highlight

**Checkpoint:** You have a working dashboard you'd be comfortable demoing in an interview. You can show it on your laptop without anything breaking.

**Engineering practices learned:**
- UI/UX basics
- Data visualization principles
- Iterative development
- User-centered thinking

---

### Sprint 6 (Weeks 11-12): Insights & Storytelling

**Learning objectives:**
- Find patterns nobody else has noticed
- Communicate findings like an analyst
- Build features that tell stories with data

**Action items:**
1. Spend a full week just *exploring* the data with your dashboard
2. Document at least 5 interesting findings (e.g. "Players in contract year overperform by X%")
3. Add a "Stories" section to your dashboard showcasing these
4. Write your first public-facing analytical post about a finding
5. Add historical comparison: "How underrated was this player last year vs this year?"
6. Create a "Hall of Fame of underrated players" automatic ranking

**AI integration:**
- Use AI to brainstorm hypotheses to test
- Have AI help you write up findings clearly
- Use AI to generate counter-arguments to test your conclusions

**Checkpoint:** End of Phase 2. You have a dashboard, real findings, and at least one written piece of analysis. **This is already enough for a strong interview story.** Take a week to celebrate, write it up, and post it somewhere public.

**Engineering practices learned:**
- Data exploration techniques
- Hypothesis testing
- Technical writing
- Building features that solve real problems

---

## Phase 3: AI Integration (Weeks 13-18)

**Phase goal:** Add predictive capabilities and integrate large language models meaningfully — not as gimmicks.

### Sprint 7 (Weeks 13-14): Classic ML Predictions

**Learning objectives:**
- Understand what ML actually is under the hood
- Train your first real model
- Learn evaluation — how do you know if a model is good?

**Action items:**
1. Frame a clear prediction problem: "Will this player be in the top 20 underrated next season?"
2. Engineer features from your historical data
3. Split your data into training and testing sets properly
4. Train 3 different models using scikit-learn (logistic regression, random forest, gradient boosting)
5. Evaluate them with proper metrics (accuracy, precision, recall, F1)
6. Deploy your best model — store predictions in your database
7. Add a "Predicted Underrated Players Next Season" view to your dashboard

**AI integration:**
- Use AI to explain ML concepts as you encounter them
- Ask AI to review your feature engineering choices
- Get AI to identify data leakage risks (a common subtle bug)

**Checkpoint:** Your dashboard now shows predictions, not just historical analysis. You can explain how your model works and what its limitations are.

**Engineering practices learned:**
- Machine learning fundamentals
- Feature engineering
- Model evaluation and validation
- Avoiding common ML pitfalls (data leakage, overfitting)

---

### Sprint 8 (Weeks 15-16): LLM-Powered Insights

**Learning objectives:**
- Integrate an LLM API into a real application
- Understand prompt engineering as a real skill
- Build features that combine traditional ML with LLM capabilities

**Action items:**
1. Sign up for the Anthropic Claude API or OpenAI API
2. Build a feature: "Explain this player's underrated score in plain English"
3. Build a feature: "Generate a scouting report comparing two players"
4. Implement proper prompt engineering — system prompts, few-shot examples
5. Add caching so you don't call the API unnecessarily and rack up costs
6. Add a "chat with your data" feature where users can ask questions
7. Implement rate limiting and cost monitoring

**AI integration:**
- This entire sprint *is* AI integration
- Learn to prompt for code, not just to write it for you
- Study existing AI-integrated apps and copy good patterns

**Checkpoint:** Your dashboard has a meaningful AI-powered feature that adds real value, not just a chatbot for the sake of it.

**Engineering practices learned:**
- API integration patterns
- Cost-conscious engineering
- Prompt engineering
- Caching strategies
- Building responsible AI features

---

### Sprint 9 (Weeks 17-18): Improving Predictions with AI

**Learning objectives:**
- Combine multiple AI techniques
- Use LLMs to help with analytical work
- Understand when to use which tool

**Action items:**
1. Use LLMs to extract insights from news articles about players (sentiment, injury reports)
2. Add this data as features to your prediction model
3. Build a "what changed?" feature — when a player's score changes, an LLM explains why
4. Add prediction confidence intervals — never just give a single number
5. Backtest your predictions: how would last year's predictions have done?
6. Document your full ML pipeline architecture

**AI integration:**
- Use LLMs to enrich structured data with unstructured insights
- Build hybrid systems where ML models do prediction and LLMs do explanation
- Practice critically evaluating AI outputs

**Checkpoint:** End of Phase 3. Your platform now has both predictions and AI-generated explanations. You understand how to combine multiple AI approaches.

**Engineering practices learned:**
- Hybrid AI architectures
- Backtesting and validation
- Confidence and uncertainty quantification
- Working across multiple data types (structured + unstructured)

---

## Phase 4: Advanced Features & Production (Weeks 19-24)

**Phase goal:** Add the impressive features that elevate this from "good project" to "wow they really thought about this." Deploy properly.

### Sprint 10 (Weeks 19-20): Video & Film Analysis (Foundation)

**Learning objectives:**
- Understand how to work with video data
- Use existing computer vision models (don't build from scratch)
- Connect video insights to your statistical analysis

**Action items:**
1. Research available NBA highlight APIs and YouTube data
2. Build a system to associate highlight clips with players in your database
3. Use a pre-trained model (like CLIP or a basketball-specific model on Hugging Face) to tag clips
4. Add a "highlight reel" view for each player
5. Use an LLM to generate written analysis of what each clip shows
6. **Be honest about scope** — you're not building YOLO from scratch, you're integrating existing tools

**AI integration:**
- Use computer vision models from Hugging Face
- Use LLMs to generate text descriptions of plays
- Don't reinvent wheels — orchestrate existing AI tools

**Checkpoint:** Each underrated player has a small highlight gallery on your dashboard with AI-generated analysis.

**Engineering practices learned:**
- Working with multimedia data
- Using pre-trained models effectively
- API orchestration
- Realistic scoping (huge skill)

---

### Sprint 11 (Weeks 21-22): Polish & Production Deployment

**Learning objectives:**
- Deploy a real application to the internet
- Add the polish that separates hobby projects from real ones
- Learn what "production-ready" means

**Action items:**
1. Migrate Streamlit to a real frontend (React with a FastAPI backend)
   - **OR** keep Streamlit but polish it heavily — this is a valid choice
2. Deploy your database to a cloud provider (Railway or Supabase)
3. Deploy your API to Railway or Render
4. Deploy your frontend to Vercel
5. Set up a real domain name
6. Add proper authentication if making it public
7. Implement rate limiting and basic security
8. Add analytics so you can see who uses it

**AI integration:**
- Use AI to help review your code for security issues
- Get AI assistance with deployment configurations
- Use AI to help you understand error messages from production

**Checkpoint:** Your project lives on the real internet at a URL you can put on a resume.

**Engineering practices learned:**
- Cloud deployment
- DNS and domains
- Authentication and security basics
- Production monitoring

---

### Sprint 12 (Weeks 23-24): Documentation, Storytelling & Iteration

**Learning objectives:**
- Tell the story of what you built
- Set up the project for continued growth
- Practice presenting it for interviews

**Action items:**
1. Write a comprehensive case study of the project
2. Record a short demo video walkthrough
3. Create a "what I learned" blog post for each phase
4. Update your LinkedIn and resume
5. Practice your interview pitch — 30 second, 2 minute, 10 minute versions
6. Identify 3 features for "version 2" but don't build them yet
7. Make the GitHub repo public and write an outstanding README

**AI integration:**
- Use AI to refine your interview pitch
- Have AI ask you tough technical questions to practice
- Get AI feedback on your documentation

**Checkpoint:** End of Phase 4. You have a production project, a story, and a presentation. **This is what gets you the senior engineer interviews.**

**Engineering practices learned:**
- Technical communication
- Building a personal brand
- Long-term project thinking
- Self-marketing

---

## How AI Should Work Throughout This Project

This is critical because it's exactly what employers will ask about. There's a **right way and a wrong way** to use AI as a developer.

### The Wrong Way (Avoid)
- Copy-pasting code you don't understand
- Asking AI to "build me X" and shipping the output
- Using AI to skip the learning of fundamentals
- Trusting AI output without verification

### The Right Way (Do This)
- **Use AI to explain concepts** — when you hit something new, ask AI to explain it 3 different ways
- **Use AI as a code reviewer** — paste your code and ask "what could go wrong here?"
- **Use AI to brainstorm** — discuss tradeoffs and design decisions
- **Use AI to find your gaps** — ask "what would a senior engineer ask me about this code?"
- **Use AI to accelerate the boring parts** — boilerplate yes, fundamentals no
- **Verify everything** — run the code, test the queries, check the math

### A Specific Workflow That Works

For every feature you build:
1. **You** define what you want to build and why (don't outsource this thinking)
2. **AI** helps you sketch the approach and identify what you don't know
3. **You** write the first version of the code
4. **AI** reviews it and suggests improvements
5. **You** decide which suggestions to take and understand why
6. **AI** helps you test edge cases
7. **You** verify it works in reality

This makes AI a senior pair programmer rather than a replacement for thinking.

---

## What "Good Engineer in the Age of AI" Looks Like

These are the practices to deliberately develop throughout this project:

| Skill | What it means | When you'll practice it |
|---|---|---|
| Reading code | Understanding code AI generates before using it | Every sprint |
| System design | Choosing architectures and explaining tradeoffs | Sprint 1, 4, 11 |
| Debugging | Finding bugs in AI-generated code | Constantly |
| Critical thinking | Knowing when AI is wrong | Sprint 7-9 |
| Communication | Explaining technical decisions to humans | Sprint 6, 12 |
| Scope management | Knowing what to build and what not to | Every sprint |
| Quality awareness | Caring about edge cases, errors, performance | Sprint 3, 11 |
| Continuous learning | Knowing what to learn next | Always |

---

## Success Metrics

How you'll know this project is working:

**Month 1-2:** You can explain what an API is, write basic SQL, and have your first commit on GitHub
**Month 3-4:** You have a dashboard with real findings and can demo it confidently
**Month 5-6:** You can have a 30-minute technical conversation about your project with a senior engineer

**The ultimate test:** Can you walk into an interview and have someone say *"Tell me about a project you built"* and have them lean forward when you describe it?

---

## Risks and How to Handle Them

| Risk | Likelihood | How to handle it |
|---|---|---|
| Losing motivation mid-project | High | Sprint 6 is a natural stopping point if needed — celebrate it |
| Getting stuck on a technical problem | High | 1 hour rule — if stuck more than 1 hour, ask for help (AI or human) |
| Scope creeping infinitely | Medium | The plan is the contract — write down new ideas in a "v2" file |
| AI doing too much of the work | High | Force yourself to write the first version of everything |
| Over-engineering early | High | Resist adding complexity until you need it |

---

## What to Do Right Now (This Week)

1. Set up your development environment (Python, VS Code, Git)
2. Create the GitHub repository for this project
3. Sign up for the NBA stats API (it's free)
4. Run a Python script that pulls one player's recent games
5. Make your first commit

That's the entire goal of week 1. Just that. If you do that this week, you're on track.

---

*This plan is a living document. Update it as you learn what works and what doesn't. Senior engineers adapt their plans — they don't follow rigid scripts.*
