import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary as ml
import requests
from openai import OpenAI

recognizer = sr.Recognizer()


def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    
def aiProcess(command):
    client = OpenAI(
    api_key = "api_key",)
    
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
            {"role": "user", "content": command}
        ]
    )
    
    return completion.choices[0].message.content
    
    
def processCommand(c):
    if c.lower() == "open google":
        webbrowser.open("https://www.google.com")
    elif "open firefox" in c.lower():
        webbrowser.open("https://www.firefox.com")
    elif "open microsoft edge" in c.lower() or "open edge" in c.lower():
        webbrowser.open("https://www.bing.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://www.facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://web.whatsapp.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://www.instagram.com")
    elif "open code with harry" in c.lower() or "open codewithharry" in c.lower():
        webbrowser.open("https://www.codewithharry.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com")
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
    elif "open stack overflow" in c.lower() or "open stackoverflow" in c.lower():
        webbrowser.open("https://stackoverflow.com")
    elif "open chatgpt" in c.lower():
        webbrowser.open("https://chatgpt.com")
    elif "open gemini" in c.lower():
        webbrowser.open("https://gemini.google.com")
    elif "open gmail" in c.lower():
        webbrowser.open("https://mail.google.com")
    elif "open drive" in c.lower() or "open google drive" in c.lower():
        webbrowser.open("https://drive.google.com")
    elif "open docs" in c.lower() or "open google docs" in c.lower():
        webbrowser.open("https://docs.google.com")
    elif "open maps" in c.lower() or "open google maps" in c.lower():
        webbrowser.open("https://maps.google.com")
    elif "open x" in c.lower() or "open twitter" in c.lower():
        webbrowser.open("https://x.com")
    elif "open reddit" in c.lower():
        webbrowser.open("https://www.reddit.com")
    elif "open discord" in c.lower():
        webbrowser.open("https://discord.com/app")
    elif "open spotify" in c.lower():
        webbrowser.open("https://open.spotify.com")
    elif "open netflix" in c.lower():
        webbrowser.open("https://www.netflix.com")
    elif "open prime video" in c.lower() or "open amazon prime" in c.lower():
        webbrowser.open("https://www.primevideo.com")
    elif "open hotstar" in c.lower() or "open jiohotstar" in c.lower():
        webbrowser.open("https://www.hotstar.com")
    elif "open amazon" in c.lower():
        webbrowser.open("https://www.amazon.in")
    elif "open flipkart" in c.lower():
        webbrowser.open("https://www.flipkart.com")
    elif "open swiggy" in c.lower():
        webbrowser.open("https://www.swiggy.com")
    elif "open zomato" in c.lower():
        webbrowser.open("https://www.zomato.com")
    elif "open irctc" in c.lower():
        webbrowser.open("https://www.irctc.co.in")
    elif "open paytm" in c.lower():
        webbrowser.open("https://paytm.com")
    elif "open notion" in c.lower():
        webbrowser.open("https://www.notion.so")
    elif "open canva" in c.lower():
        webbrowser.open("https://www.canva.com")
    elif "open figma" in c.lower():
        webbrowser.open("https://www.figma.com")
    elif "open leetcode" in c.lower():
        webbrowser.open("https://leetcode.com")
    elif "open geeksforgeeks" in c.lower() or "open gfg" in c.lower():
        webbrowser.open("https://www.geeksforgeeks.org")
    elif "open w3schools" in c.lower():
        webbrowser.open("https://www.w3schools.com")
    elif "open mdn" in c.lower():
        webbrowser.open("https://developer.mozilla.org")
    elif "open wikipedia" in c.lower():
        webbrowser.open("https://www.wikipedia.org")
    elif "open chess" in c.lower():
        webbrowser.open("https://www.chess.com")
    elif "open twitch" in c.lower():
        webbrowser.open("https://www.twitch.tv")
    elif "open kaggle" in c.lower():
        webbrowser.open("https://www.kaggle.com")
    elif "open colab" in c.lower() or "open google colab" in c.lower():
        webbrowser.open("https://colab.research.google.com")
    elif "open hugging face" in c.lower() or "open huggingface" in c.lower():
        webbrowser.open("https://huggingface.co")
    elif "open streamlit" in c.lower() or "open streamlit cloud" in c.lower():
        webbrowser.open("https://share.streamlit.io")
    elif "open vercel" in c.lower():
        webbrowser.open("https://vercel.com/login")
    elif "open render" in c.lower():
        webbrowser.open("https://dashboard.render.com")
    elif "open netlify" in c.lower():
        webbrowser.open("https://app.netlify.com")
    elif "open replit" in c.lower():
        webbrowser.open("https://replit.com")
    elif "open codepen" in c.lower():
        webbrowser.open("https://codepen.io")
    elif "open docker hub" in c.lower():
        webbrowser.open("https://hub.docker.com")
    elif "open postman" in c.lower():
        webbrowser.open("https://web.postman.co")
    elif "open openrouter" in c.lower():
        webbrowser.open("https://openrouter.ai")
    elif "open sheets" in c.lower() or "open google sheets" in c.lower():
        webbrowser.open("https://sheets.google.com")
    elif "open slides" in c.lower() or "open google slides" in c.lower():
        webbrowser.open("https://slides.google.com")
    elif "open calendar" in c.lower() or "open google calendar" in c.lower():
        webbrowser.open("https://calendar.google.com")
    elif "open meet" in c.lower() or "open google meet" in c.lower():
        webbrowser.open("https://meet.google.com")
    elif "open keep" in c.lower() or "open google keep" in c.lower():
        webbrowser.open("https://keep.google.com")
    elif "open photos" in c.lower() or "open google photos" in c.lower():
        webbrowser.open("https://photos.google.com")
    elif "open translate" in c.lower() or "open google translate" in c.lower():
        webbrowser.open("https://translate.google.com")
    elif "open classroom" in c.lower() or "open google classroom" in c.lower():
        webbrowser.open("https://classroom.google.com")
    elif "open scholar" in c.lower() or "open google scholar" in c.lower():
        webbrowser.open("https://scholar.google.com")
    elif "open arxiv" in c.lower():
        webbrowser.open("https://arxiv.org")
    elif "open papers with code" in c.lower():
        webbrowser.open("https://paperswithcode.com")
    elif "open perplexity" in c.lower():
        webbrowser.open("https://www.perplexity.ai")
    elif "open claude" in c.lower():
        webbrowser.open("https://claude.ai")
    elif "open groq" in c.lower():
        webbrowser.open("https://console.groq.com")
    elif "open telegram" in c.lower():
        webbrowser.open("https://web.telegram.org")
    elif "open slack" in c.lower():
        webbrowser.open("https://app.slack.com")
    elif "open zoom" in c.lower():
        webbrowser.open("https://zoom.us/join")
    elif "open trello" in c.lower():
        webbrowser.open("https://trello.com")
    elif "open jira" in c.lower():
        webbrowser.open("https://www.atlassian.com/software/jira")
    elif "open linear" in c.lower():
        webbrowser.open("https://linear.app")
    elif "open miro" in c.lower():
        webbrowser.open("https://miro.com")
    elif "open excalidraw" in c.lower():
        webbrowser.open("https://excalidraw.com")
    elif "open photopea" in c.lower():
        webbrowser.open("https://www.photopea.com")
    elif "open soundcloud" in c.lower():
        webbrowser.open("https://soundcloud.com")
    elif "open youtube music" in c.lower():
        webbrowser.open("https://music.youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = ml.music[song]
        webbrowser.open(link)
        
    elif "news" in c.lower():
        News_API = "api_key"

        speak("What specific news topic are you interested in?")

        topic = input("Enter news topic: ")

        News_API = "your_api_key"

        url = f"https://newsapi.org/v2/everything?q={topic}&language=en&sortBy=publishedAt&apiKey={News_API}"

        r = requests.get(url)

        if r.status_code == 200:

            data = r.json()

            articles = data.get("articles", [])

            if articles:
                for article in articles:
                    speak(article["title"])

            else:
                speak("Sorry, no news found on this topic.")

        else:
            speak("Sorry, I could not fetch the news.")

        
    else:
        output = aiProcess(c)
        print(output)
        speak(output)
        

    
    
if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=3, phrase_time_limit=3)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yes Sir.")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)


        except Exception as e:
            print(f"Error; {0}, {e}")
            