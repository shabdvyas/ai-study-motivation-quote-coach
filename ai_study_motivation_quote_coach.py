"""AI Study Motivation Quote Coach - pure stdlib demo."""
import hashlib
from dataclasses import dataclass, field
from datetime import date

QUOTES = {
 "tired": [("Rest if you must, but do not quit.", "John Greenleaf Whittier"),
           ("It always seems impossible until it is done.", "Nelson Mandela")],
 "exam": [("Success is the sum of small efforts repeated daily.", "Robert Collier"),
          ("The expert in anything was once a beginner.", "Helen Hayes")],
 "distracted": [("Where focus goes, energy flows.", "Tony Robbins"),
                ("Discipline is choosing what you want most.", "Abraham Lincoln")],
 "confident": [("Whether you think you can or cannot, you are right.", "Henry Ford"),
               ("Believe you can and you are halfway there.", "Theodore Roosevelt")],
 "general": [("Education is the most powerful weapon to change the world.", "Nelson Mandela"),
             ("An investment in knowledge pays the best interest.", "Benjamin Franklin"),
             ("The beautiful thing about learning is nobody can take it away.", "B.B. King")],
}
MICRO_GOALS = ["Revise 10 flashcards", "Solve 5 practice questions",
               "Teach one topic aloud for 5 minutes",
               "Write a one-page summary from memory",
               "Review yesterday's mistakes"]

@dataclass
class StudyLog:
    sessions: list = field(default_factory=list)
    def add(self, day_offset, minutes):
        self.sessions.append((day_offset, minutes))
    def streak(self):
        days = sorted({d for d, _ in self.sessions}, reverse=True)
        streak, expected = 0, days[0] if days else None
        for d in days:
            if d == expected:
                streak += 1; expected -= 1
            else:
                break
        return streak
    def total_minutes(self):
        return sum(m for _, m in self.sessions)
    def consistency(self, window=7):
        active = len({d for d, _ in self.sessions if d > -window})
        return round(active / window * 100, 1)

class MotivationCoach:
    def quote_for(self, mood="general", seed_text=None):
        pool = QUOTES.get(mood.lower(), QUOTES["general"])
        seed = seed_text or date.today().isoformat()
        idx = int(hashlib.md5((seed + mood).encode()).hexdigest(), 16) % len(pool)
        return pool[idx]
    def level(self, streak):
        for limit, label in [(21,"Unstoppable"),(14,"On fire"),(7,"Building momentum"),
                             (3,"Warming up"),(1,"Started - keep going")]:
            if streak >= limit: return label
        return "Day zero - start today"
    def daily_plan(self, mood, focus_minutes=50):
        quote, author = self.quote_for(mood)
        blocks = max(1, focus_minutes // 25)
        plan = [f"Focus block {i+1}: 25 min study + 5 min break"
                for i in range(blocks)]
        return quote, author, plan, MICRO_GOALS[:3]
    def report(self, mood, log, focus_minutes=75):
        quote, author, plan, goals = self.daily_plan(mood, focus_minutes)
        lines = ["=== AI Study Motivation Quote Coach ===",
                 f"Mood: {mood}",
                 f'Quote: "{quote}" - {author}',
                 f"Streak: {log.streak()} days ({self.level(log.streak())}) | "
                 f"Total focus: {log.total_minutes()} min | "
                 f"7-day consistency: {log.consistency()}%",
                 "Today's plan:"]
        lines += [f"  - {p}" for p in plan]
        lines.append("Micro-goals:")
        lines += [f"  [ ] {g}" for g in goals]
        lines.append("Coach tip: start with just 5 minutes - momentum follows.")
        return "\n".join(lines)

def main():
    log = StudyLog()
    for offset, minutes in [(0,75),(-1,60),(-2,90),(-3,45),(-4,60),(-6,30)]:
        log.add(offset, minutes)
    coach = MotivationCoach()
    print(coach.report("exam", log, focus_minutes=75))
    print()
    for mood in ["tired", "distracted", "confident"]:
        q, a = coach.quote_for(mood, seed_text="demo")
        print(f"{mood:<11} \"{q}\" - {a}")

if __name__ == "__main__":
    main()
