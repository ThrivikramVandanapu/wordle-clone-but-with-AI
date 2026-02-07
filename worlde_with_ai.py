def mappy(word, guess, screen):
    for i in range(len(word)):
        if word[i] == guess[i]:
            screen[i] = word[i]
    return screen
import requests
a="give a 5 letter word, with out any explanation"
url = "http://localhost:11434/api/generate"

data = {
    "model": "gpt-oss:120b-cloud",
    "prompt": a,
    "stream": False
}

def hint(word):
    data = {
        "model": "gpt-oss:120b-cloud",
        "prompt": "give a very small hint for the word," + word + " in one line, it should be very ambiguous",
        "stream": False
    }
    url = "http://localhost:11434/api/generate"
    response = requests.post(url, json=data)
    hint_word = response.json()["response"].strip()
    return hint_word
print("thinking a word...")
response = requests.post(url, json=data)
word = response.json()["response"].strip().lower()
print("word chosen")
print("welcome to wordle")
l=0
screen=["_","_","_","_","_"]
while(True):
 l=l+1
 chwrd=[]
 for x in word:
     chwrd.append(x)
 guess=input(f"type your {len(word)} letter guess:-")
 if guess=="hint":
        print("thinking...")
        h=hint(word)
        print("here is a hint for you: ",h)
        l=l-1
        continue
 if len(guess)>len(word):
    print("your guess is too long, try again")
    l=l-1
    continue
 if len(guess)<len(word):   
    print("your guess is too short, try again")
    l=l-1
    continue
 wordtype=[]
 result=[]
 i=0
 k=0
 while(i<len(word)):
  if word[i]==guess[i]:
   wordtype.append("True")
  elif guess[i] in word:
   wordtype.append("is in wrong place")
  elif guess[i] not in word:
   wordtype.append("False")  
  i=i+1
 for x in guess:
       result.append(x+" "+wordtype[k])
       k=k+1 
 print(result)
 if(word!=guess and l<6):
        print(f"you have {6-l} attempts left")
 if(word==guess):
     print("you won")
     break
 if(l==6):
        print("you lost")
        print(f"the word was {word}")
        break
 screen=mappy(word,guess,screen)
 print("current progress: ",screen)