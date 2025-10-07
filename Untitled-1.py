import random 


cr= 0 
qs = 0 
text = "N/A" 
cor = "N/A"

questions = [
    {
        "text": """What continent is France in?
A. Europe
B. Africa
C. Asia
D. South America""",
        "answer": "a"
    },
    {
        "text": """What is the capital of Japan?
A. Beijing
B. Hong Kong
C. Tokyo
D. Yokohama""",
        "answer": "c"
    },
    {
        "text": """Which planet is known as the Red Planet?
A. Venus
B. Mars
C. Jupiter
D. Saturn""",
        "answer": "b"
    }
]



play = input("Dow you want to play a trivia?").strip().lower()
if play == "yes":
  print("type end to stop.")
  print("")

while play == "yes" and questions: 
  pick = random.choice(questions)
  res = input(pick["text"]).strip().lower()
  if res == "end" :
    play = "no"
  elif res == pick["answer"]:
    qs += 1
    cr += 1
  else:
    qs += 1
  questions.remove(pick)
  print("")

if qs == 0:
   print("Oh well, see you next time!")

else:
  score = (cr / qs) * 100
  print(f"Congratulations! You have scored {score:.2f}% and answered {qs} questions!")
  print("Thank's for playing!")
  

  