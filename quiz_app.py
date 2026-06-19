import random
import time

# ─── Quiz Questions ───────────────────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "What is the capital of France?",
        "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
        "answer": "C"
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "answer": "C"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["A) Thomas Edison", "B) Alexander Graham Bell", "C) Nikola Tesla", "D) Albert Einstein"],
        "answer": "B"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "In which year did World War II end?",
        "options": ["A) 1943", "B) 1944", "C) 1945", "D) 1946"],
        "answer": "C"
    },
    {
        "question": "What is the chemical symbol for Gold?",
        "options": ["A) Go", "B) Gd", "C) Au", "D) Ag"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["A) Vincent van Gogh", "B) Pablo Picasso", "C) Leonardo da Vinci", "D) Michelangelo"],
        "answer": "C"
    },
    {
        "question": "What is the fastest land animal?",
        "options": ["A) Lion", "B) Horse", "C) Cheetah", "D) Leopard"],
        "answer": "C"
    },
    {
        "question": "How many sides does a hexagon have?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "answer": "B"
    },
]

# ─── Colors ───────────────────────────────────────────────────────────────────
class Colors:
    HEADER   = '\033[95m'
    BLUE     = '\033[94m'
    CYAN     = '\033[96m'
    GREEN    = '\033[92m'
    YELLOW   = '\033[93m'
    RED      = '\033[91m'
    BOLD     = '\033[1m'
    RESET    = '\033[0m'

# ─── Helper Functions ─────────────────────────────────────────────────────────
def print_banner():
    print(f"""
{Colors.CYAN}{Colors.BOLD}
╔══════════════════════════════════════╗
║       🧠  GENERAL KNOWLEDGE QUIZ     ║
║          CLI Edition  v1.0           ║
╚══════════════════════════════════════╝
{Colors.RESET}""")

def print_divider():
    print(f"{Colors.BLUE}{'─' * 42}{Colors.RESET}")

def get_grade(score, total):
    pct = (score / total) * 100
    if pct == 100:
        return "🏆 Perfect Score! Legend!"
    elif pct >= 80:
        return "🥇 Excellent!"
    elif pct >= 60:
        return "🥈 Good Job!"
    elif pct >= 40:
        return "🥉 Keep Practicing!"
    else:
        return "😅 Better luck next time!"

# ─── Main Quiz Logic ──────────────────────────────────────────────────────────
def run_quiz():
    print_banner()
    name = input(f"{Colors.YELLOW}Enter your name: {Colors.RESET}").strip() or "Player"
    
    num_q = len(QUESTIONS)
    print(f"\n{Colors.CYAN}Hey {name}! You'll get {num_q} questions.{Colors.RESET}")
    print(f"{Colors.CYAN}Type A, B, C, or D to answer. Let's go! 🚀{Colors.RESET}\n")
    input(f"{Colors.YELLOW}Press Enter to start...{Colors.RESET}")

    questions = random.sample(QUESTIONS, num_q)
    score = 0
    results = []

    for i, q in enumerate(questions, 1):
        print_divider()
        print(f"\n{Colors.BOLD}Q{i}/{num_q}: {q['question']}{Colors.RESET}\n")
        for opt in q["options"]:
            print(f"  {Colors.CYAN}{opt}{Colors.RESET}")
        print()

        while True:
            answer = input(f"{Colors.YELLOW}Your answer (A/B/C/D): {Colors.RESET}").strip().upper()
            if answer in ["A", "B", "C", "D"]:
                break
            print(f"{Colors.RED}Invalid! Please enter A, B, C, or D.{Colors.RESET}")

        if answer == q["answer"]:
            print(f"{Colors.GREEN}✅ Correct!{Colors.RESET}")
            score += 1
            results.append(("✅", q["question"], q["answer"]))
        else:
            correct_opt = next(o for o in q["options"] if o.startswith(q["answer"]))
            print(f"{Colors.RED}❌ Wrong! Correct answer: {correct_opt}{Colors.RESET}")
            results.append(("❌", q["question"], q["answer"]))

        time.sleep(0.5)

    # ─── Results Screen ───────────────────────────────────────────────────────
    print_divider()
    print(f"\n{Colors.BOLD}{Colors.HEADER}📊 QUIZ COMPLETE — Results for {name}{Colors.RESET}\n")
    for status, question, _ in results:
        print(f"  {status} {question}")
    
    print_divider()
    print(f"\n{Colors.BOLD}Score: {Colors.GREEN}{score}/{num_q}{Colors.RESET}")
    print(f"Grade: {Colors.YELLOW}{get_grade(score, num_q)}{Colors.RESET}\n")

    # ─── Play Again ───────────────────────────────────────────────────────────
    again = input(f"{Colors.CYAN}Play again? (y/n): {Colors.RESET}").strip().lower()
    if again == "y":
        run_quiz()
    else:
        print(f"\n{Colors.GREEN}Thanks for playing, {name}! Bye! 👋{Colors.RESET}\n")

# ─── Entry Point ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_quiz()
