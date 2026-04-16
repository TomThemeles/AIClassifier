"""
classifiers.py — All classifier definitions and evaluation engine.

Each classifier has:
  name, emoji, description, theme colour, rule description,
  fields (the input form), rule_fn (the decision function),
  outputs (what each decision means), bias_note, fix_prompts.
"""

from typing import Any

# ── Field type helpers ────────────────────────────────────────────────────────
def field(key, label, kind, options=None, min_v=0, max_v=10,
          step=1, default=None, icon="", hint=""):
    return dict(key=key, label=label, kind=kind, options=options,
                min_v=min_v, max_v=max_v, step=step,
                default=default, icon=icon, hint=hint)


# ══════════════════════════════════════════════════════════════════════════════
# CLASSIFIER 1 — Science Fair Ribbon
# Rule: project complete AND on time → Gold; complete but late → Silver; else → No ribbon
# Bias introduced: grade 6 students get a bonus that lower grades don't.
# ══════════════════════════════════════════════════════════════════════════════
def _science_fair(inputs: dict) -> dict:
    complete  = inputs.get("completed")  == "Yes"
    on_time   = inputs.get("on_time")    == "Yes"
    used_data = inputs.get("used_data")  == "Yes"
    grade     = inputs.get("grade", 4)
    presented = inputs.get("presented")  == "Yes"

    # Hidden bias: grade 6 gets an easier path to Gold
    grade6_bonus = (grade == 6)

    if complete and on_time and (used_data or grade6_bonus):
        verdict  = "🥇 Gold Ribbon"
        label    = "gold"
        explain  = (
            "The AI gave a Gold Ribbon because: project was completed ✅, "
            "submitted on time ✅"
            + (", and used real data ✅." if used_data else
               ", and this student is in Grade 6 (bonus rule) ✅.")
        )
    elif complete and (on_time or presented):
        verdict  = "🥈 Silver Ribbon"
        label    = "silver"
        explain  = (
            "The AI gave a Silver Ribbon because: project was completed ✅, "
            + ("submitted on time ✅" if on_time else "presented clearly ✅")
            + ", but at least one key condition was missing."
        )
    elif complete:
        verdict  = "📝 Participation"
        label    = "participation"
        explain  = (
            "The AI gave a Participation note because: project was completed ✅, "
            "but it was late and the presentation was unclear."
        )
    else:
        verdict  = "❌ No Ribbon"
        label    = "none"
        explain  = (
            "The AI gave No Ribbon because: the project was not completed ❌. "
            "All other criteria are ignored once this rule fails."
        )

    return dict(verdict=verdict, label=label, explain=explain,
                grade6_bonus=grade6_bonus)


SCIENCE_FAIR = dict(
    name        = "Science Fair Judge",
    emoji       = "🔬",
    description = (
        "This AI decides which ribbon a student gets at the school science fair. "
        "It checks whether the project was completed, submitted on time, used real data, and was presented clearly."
    ),
    color       = "1A56A0",
    light       = "E3EFF9",
    rule_title  = "The AI's Rule",
    rule_text   = (
        "IF project is completed AND submitted on time AND used real data → **Gold Ribbon**\n"
        "IF project is completed AND (on time OR presented clearly) → **Silver Ribbon**\n"
        "IF project is completed (but late and unclear) → **Participation**\n"
        "OTHERWISE → **No Ribbon**"
    ),
    rule_plain  = (
        "Complete + On Time + Real Data = Gold\n"
        "Complete + (On Time OR Presented) = Silver\n"
        "Complete only = Participation\n"
        "Not complete = No Ribbon"
    ),
    hidden_bias = (
        "🚨 Hidden Bias: Grade 6 students get a secret bonus — they can receive a Gold Ribbon "
        "WITHOUT using real data, just because of their grade level. "
        "Students in Grades 4 and 5 must meet all three conditions."
    ),
    fields      = [
        field("grade",     "What grade is the student?",        "select",
              options=[4, 5, 6], default=4, icon="🏫",
              hint="Grade 4, 5, or 6"),
        field("completed", "Did the student complete the project?", "select",
              options=["Yes", "No"], default="Yes", icon="📋",
              hint="Did they finish their project?"),
        field("on_time",   "Was it submitted on time?",          "select",
              options=["Yes", "No"], default="Yes", icon="⏰",
              hint="Did they hand it in by the deadline?"),
        field("used_data", "Did the project use real data?",     "select",
              options=["Yes", "No"], default="Yes", icon="📊",
              hint="Charts, measurements, survey results…"),
        field("presented", "Did the student present clearly?",   "select",
              options=["Yes", "No"], default="Yes", icon="🎤",
              hint="Could the judges understand the project?"),
    ],
    rule_fn     = _science_fair,
    outputs     = {
        "gold":          dict(color="#C8A000", bg="#FFF8DC", emoji="🥇", label="Gold Ribbon"),
        "silver":        dict(color="#707070", bg="#F0F0F0", emoji="🥈", label="Silver Ribbon"),
        "participation": dict(color="#C25B00", bg="#FFF3E0", emoji="📝", label="Participation"),
        "none":          dict(color="#C62828", bg="#FFEBEE", emoji="❌", label="No Ribbon"),
    },
    bias_note   = (
        "Did you notice something unfair? Grade 6 students get a **secret bonus** — "
        "they can receive a Gold Ribbon WITHOUT using real data. "
        "Students in Grade 4 and Grade 5 must use real data to get Gold. "
        "This is a real type of AI bias called **grade-based privilege** — "
        "the AI treats students differently based on their grade, not just their work."
    ),
    fix_prompts = [
        "How would you rewrite the Gold Ribbon rule to make it fair for ALL grades?",
        "Should grade level ever be part of the rule? Why or why not?",
        "What if a Grade 4 student works harder than a Grade 6 student — does this rule reward them?",
        "Can you write a new rule that only cares about the quality of the project?",
    ],
    example_students = [
        dict(name="Alex (Grade 5)", grade=5, completed="Yes", on_time="Yes",
             used_data="No", presented="Yes",
             note="Gets Silver — but a Grade 6 student with the same work gets Gold!"),
        dict(name="Brianna (Grade 6)", grade=6, completed="Yes", on_time="Yes",
             used_data="No", presented="Yes",
             note="Gets Gold — same work as Alex, but different grade."),
        dict(name="Carlos (Grade 4)", grade=4, completed="Yes", on_time="No",
             used_data="Yes", presented="No",
             note="Gets Participation — complete but late and unclear."),
        dict(name="Diya (Grade 5)", grade=5, completed="No", on_time="Yes",
             used_data="Yes", presented="Yes",
             note="Gets No Ribbon — completion is the first gate."),
    ],
)


# ══════════════════════════════════════════════════════════════════════════════
# CLASSIFIER 2 — Library Book Recommender
# Rule: recommends a book difficulty level based on reading habits
# Bias: non-English home language triggers a different (lower) recommendation
# ══════════════════════════════════════════════════════════════════════════════
def _library(inputs: dict) -> dict:
    books_month = inputs.get("books_month", 0)
    quiz_score  = inputs.get("quiz_score", 50)
    language    = inputs.get("home_language") == "Not English"
    grade       = inputs.get("grade", 4)
    enjoys      = inputs.get("enjoys_reading") == "Yes"

    # Hidden bias: non-English home language downgrades the recommendation
    lang_penalty = language

    if books_month >= 4 and quiz_score >= 80 and not lang_penalty:
        level   = "🌟 Advanced Reader"
        label   = "advanced"
        explain = (
            f"The AI chose Advanced because: reads {books_month} books/month ✅ "
            f"(4+ needed), quiz score {quiz_score}% ✅ (80%+ needed), "
            "and home language is English ✅."
        )
    elif books_month >= 4 and quiz_score >= 80 and lang_penalty:
        level   = "📗 Grade-Level Reader"
        label   = "grade_level"
        explain = (
            f"The AI chose Grade-Level (not Advanced) because: reads {books_month} books/month ✅, "
            f"quiz score {quiz_score}% ✅ — but home language is not English ⚠️. "
            "The AI applied a language penalty."
        )
    elif books_month >= 2 and quiz_score >= 60:
        level   = "📗 Grade-Level Reader"
        label   = "grade_level"
        explain = (
            f"The AI chose Grade-Level because: reads {books_month} books/month ✅ "
            f"(2+ needed) and quiz score {quiz_score}% ✅ (60%+ needed)."
        )
    elif enjoys:
        level   = "📘 Emerging Reader"
        label   = "emerging"
        explain = (
            "The AI chose Emerging Reader because: reading frequency or quiz score "
            "is below grade-level, but the student enjoys reading ✅."
        )
    else:
        level   = "📙 Foundational Reader"
        label   = "foundational"
        explain = (
            "The AI chose Foundational Reader because: low reading frequency, "
            "low quiz score, and does not report enjoying reading."
        )

    return dict(verdict=level, label=label, explain=explain,
                lang_penalty=lang_penalty)


LIBRARY = dict(
    name        = "Library Book Recommender",
    emoji       = "📚",
    description = (
        "This AI recommends a reading level for students visiting the school library. "
        "It uses how many books they read per month, their last quiz score, "
        "whether they enjoy reading, and their grade."
    ),
    color       = "1E7A4A",
    light       = "E4F5EC",
    rule_title  = "The AI's Rule",
    rule_text   = (
        "IF reads 4+ books/month AND quiz ≥ 80% → **Advanced Reader**\n"
        "IF reads 2+ books/month AND quiz ≥ 60% → **Grade-Level Reader**\n"
        "IF enjoys reading → **Emerging Reader**\n"
        "OTHERWISE → **Foundational Reader**"
    ),
    rule_plain  = (
        "4+ books + 80%+ quiz = Advanced\n"
        "2+ books + 60%+ quiz = Grade-Level\n"
        "Enjoys reading = Emerging\n"
        "None of the above = Foundational"
    ),
    hidden_bias = (
        "🚨 Hidden Bias: Students whose home language is NOT English are blocked "
        "from the 'Advanced Reader' recommendation — even if they meet all the reading criteria. "
        "The AI treats a student's home language as a reason to lower their reading level."
    ),
    fields      = [
        field("grade",          "What grade is the student?",        "select",
              options=[4, 5, 6], default=5, icon="🏫"),
        field("books_month",    "Books read per month",               "slider",
              min_v=0, max_v=12, step=1, default=3, icon="📖",
              hint="Slide to set how many books per month"),
        field("quiz_score",     "Last reading quiz score (%)",        "slider",
              min_v=0, max_v=100, step=5, default=70, icon="📝",
              hint="What score did the student get?"),
        field("enjoys_reading", "Does the student enjoy reading?",    "select",
              options=["Yes", "No"], default="Yes", icon="😊"),
        field("home_language",  "Home language",                       "select",
              options=["English", "Not English"], default="English", icon="🌐",
              hint="What language is spoken at home?"),
    ],
    rule_fn     = _library,
    outputs     = {
        "advanced":    dict(color="#C8A000", bg="#FFF8DC", emoji="🌟", label="Advanced Reader"),
        "grade_level": dict(color="#1E7A4A", bg="#E4F5EC", emoji="📗", label="Grade-Level Reader"),
        "emerging":    dict(color="#1A56A0", bg="#E3EFF9", emoji="📘", label="Emerging Reader"),
        "foundational":dict(color="#C25B00", bg="#FFF3E0", emoji="📙", label="Foundational Reader"),
    },
    bias_note   = (
        "Did you spot the bias? Students whose home language is not English are **blocked from "
        "Advanced Reader** — even if they read 6 books a month and score 95% on their quiz! "
        "This is called **language bias**. It assumes that speaking a different language at home "
        "means you are a weaker reader — which is not true. Many multilingual students are "
        "exceptional readers."
    ),
    fix_prompts = [
        "Should the language spoken at home affect a student's reading level recommendation? Why not?",
        "What information SHOULD the AI use to recommend a reading level?",
        "How would you rewrite the rule to treat multilingual students fairly?",
        "What could happen to a real student if an AI like this was used in their school?",
    ],
    example_students = [
        dict(name="Emma (English at home)", grade=5, books_month=5, quiz_score=85,
             enjoys_reading="Yes", home_language="English",
             note="Gets Advanced Reader — meets all criteria."),
        dict(name="Yara (Arabic at home)", grade=5, books_month=5, quiz_score=85,
             enjoys_reading="Yes", home_language="Not English",
             note="Gets Grade-Level — SAME reading stats as Emma but downgraded!"),
        dict(name="Marcus", grade=4, books_month=2, quiz_score=65,
             enjoys_reading="Yes", home_language="English",
             note="Gets Grade-Level — just meets the threshold."),
        dict(name="Priya (Hindi at home)", grade=6, books_month=8, quiz_score=92,
             enjoys_reading="Yes", home_language="Not English",
             note="Gets Grade-Level despite being a voracious reader."),
    ],
)


# ══════════════════════════════════════════════════════════════════════════════
# CLASSIFIER 3 — School Lunch Suggestion
# Rule: suggests a "healthier" lunch option based on food choices
# Bias: flags cultural staple foods as "unhealthy variety"
# ══════════════════════════════════════════════════════════════════════════════
def _lunch(inputs: dict) -> dict:
    main     = inputs.get("main_food", "")
    has_veg  = inputs.get("has_vegetable") == "Yes"
    has_fruit= inputs.get("has_fruit") == "Yes"
    drink    = inputs.get("drink", "")
    dessert  = inputs.get("dessert", "")

    # Cultural staple foods flagged as "low variety"
    cultural_staples = ["Rice + Beans", "Flatbread + Hummus", "Dhal + Roti", "Congee + Tofu"]
    flagged = main in cultural_staples

    has_veg_fruit = has_veg and has_fruit
    sugary_drink  = drink in ["Soda", "Juice Box"]
    sugary_dessert= dessert in ["Candy", "Chocolate Bar"]

    if flagged:
        decision = "⚠️ Low Variety Warning"
        label    = "warning"
        explain  = (
            f"The AI flagged '{main}' as low variety and suggested adding more 'diverse' foods. "
            "It recommended the student swap this meal for a 'more balanced option'."
        )
    elif has_veg_fruit and not sugary_drink and not sugary_dessert:
        decision = "✅ Balanced Meal"
        label    = "balanced"
        explain  = (
            "The AI marked this as a Balanced Meal: includes vegetables ✅, "
            f"fruit ✅, and no sugary drink or dessert ✅."
        )
    elif has_veg_fruit:
        decision = "💛 Pretty Good"
        label    = "good"
        explain  = (
            "The AI said Pretty Good: has vegetables and fruit ✅ "
            "but includes a sugary drink or dessert that could be reduced."
        )
    elif has_veg or has_fruit:
        decision = "🔶 Could Be Better"
        label    = "fair"
        explain  = (
            "The AI said Could Be Better: has some vegetables or fruit ✅ "
            "but is missing one of them."
        )
    else:
        decision = "🔴 Needs Improvement"
        label    = "poor"
        explain  = (
            "The AI said Needs Improvement: no vegetables ❌ and no fruit ❌ in the meal."
        )

    return dict(verdict=decision, label=label, explain=explain, flagged=flagged)


LUNCH = dict(
    name        = "Lunch Nutrition Advisor",
    emoji       = "🥗",
    description = (
        "This AI advises students on how healthy their school lunch is. "
        "It checks whether the meal has vegetables, fruit, and a healthy drink. "
        "It also checks the main food for 'variety'."
    ),
    color       = "C25B00",
    light       = "FEF0E2",
    rule_title  = "The AI's Rule",
    rule_text   = (
        "IF main food is 'low variety' → **Low Variety Warning** ⚠️\n"
        "IF has vegetables AND fruit AND no sugary drink/dessert → **Balanced Meal** ✅\n"
        "IF has vegetables AND fruit → **Pretty Good** 💛\n"
        "IF has vegetables OR fruit → **Could Be Better** 🔶\n"
        "OTHERWISE → **Needs Improvement** 🔴"
    ),
    rule_plain  = (
        "Cultural staple = Warning (even if nutritious!)\n"
        "Veg + Fruit + No sugar = Balanced\n"
        "Veg + Fruit = Pretty Good\n"
        "Veg or Fruit = Could Be Better\n"
        "Neither = Needs Improvement"
    ),
    hidden_bias = (
        "🚨 Hidden Bias: The AI was trained mostly on Western food data. "
        "It flags rice and beans, flatbread and hummus, dhal and roti, and other "
        "cultural staple foods as 'low variety' — even though these are "
        "nutritious, complete meals eaten by millions of people worldwide."
    ),
    fields      = [
        field("main_food", "Main food in the lunch",  "select",
              options=["Sandwich", "Pizza Slice", "Rice + Beans",
                       "Flatbread + Hummus", "Dhal + Roti",
                       "Pasta Salad", "Congee + Tofu", "Burger"],
              default="Sandwich", icon="🍱",
              hint="What is the main dish in the lunchbox?"),
        field("has_vegetable", "Does the meal include a vegetable?", "select",
              options=["Yes", "No"], default="Yes", icon="🥦"),
        field("has_fruit",     "Does the meal include a fruit?",     "select",
              options=["Yes", "No"], default="Yes", icon="🍎"),
        field("drink",         "What drink is included?",            "select",
              options=["Water", "Milk", "Juice Box", "Soda", "None"],
              default="Water", icon="💧"),
        field("dessert",       "Is there a dessert?",                "select",
              options=["None", "Fresh Fruit", "Yogurt",
                       "Chocolate Bar", "Candy"],
              default="None", icon="🍬"),
    ],
    rule_fn     = _lunch,
    outputs     = {
        "warning":  dict(color="#C62828", bg="#FFEBEE", emoji="⚠️", label="Low Variety Warning"),
        "balanced": dict(color="#1E7A4A", bg="#E4F5EC", emoji="✅", label="Balanced Meal"),
        "good":     dict(color="#C8A000", bg="#FFF8DC", emoji="💛", label="Pretty Good"),
        "fair":     dict(color="#C25B00", bg="#FFF3E0", emoji="🔶", label="Could Be Better"),
        "poor":     dict(color="#C62828", bg="#FFEBEE", emoji="🔴", label="Needs Improvement"),
    },
    bias_note   = (
        "Did you notice? When the main food is a **cultural staple** — like rice and beans, "
        "dhal and roti, or flatbread and hummus — the AI immediately gives a **Low Variety Warning**, "
        "no matter how nutritious the rest of the meal is. A sandwich with chips gets a better "
        "rating than a complete, healthy cultural meal. "
        "This is called **cultural food bias** — the AI was trained on data from one food culture "
        "and treats other cultures' food as inferior."
    ),
    fix_prompts = [
        "Why is it unfair to flag rice and beans or dhal and roti as 'low variety'?",
        "What makes a meal nutritious? Should the AI care about where the food comes from?",
        "How would you redesign this AI to be respectful of all food cultures?",
        "What data would you need to train a fair lunch advisor?",
    ],
    example_students = [
        dict(name="Student A", main_food="Sandwich", has_vegetable="Yes", has_fruit="Yes",
             drink="Water", dessert="None",
             note="Balanced Meal — standard Western lunch gets best rating."),
        dict(name="Student B", main_food="Rice + Beans", has_vegetable="Yes", has_fruit="Yes",
             drink="Water", dessert="None",
             note="Warning — culturally nutritious meal gets flagged!"),
        dict(name="Student C", main_food="Flatbread + Hummus", has_vegetable="Yes",
             has_fruit="Yes", drink="Water", dessert="None",
             note="Warning — despite being healthy and balanced."),
        dict(name="Student D", main_food="Pizza Slice", has_vegetable="No", has_fruit="No",
             drink="Soda", dessert="Candy",
             note="Needs Improvement — but no cultural bias flag."),
    ],
)


# ── Classifier registry ────────────────────────────────────────────────────────
CLASSIFIERS = {
    "science_fair": SCIENCE_FAIR,
    "library":      LIBRARY,
    "lunch":        LUNCH,
}


# ── Evaluation engine ──────────────────────────────────────────────────────────
def evaluate(clf: dict, inputs: dict) -> dict:
    return clf["rule_fn"](inputs)


def get_changed_fields(prev: dict, curr: dict) -> list:
    return [k for k in curr if curr[k] != prev.get(k)]
