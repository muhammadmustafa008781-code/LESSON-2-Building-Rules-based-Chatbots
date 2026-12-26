import colorama

from colorama import Fore, Style

from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN}======= WELCOME TO SENTIMENT SPY! ======={Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA}ENTER YOUR NAME: {Style.RESET_ALL} ").strip()

print(f"Type a Sentence and I will analyze your sentences with TextBlob and show you the sentiment.")

print(f"Type {Fore.RED}'EXIT'{Fore.YELLOW} to quit.{Style.RESET_ALL}\n")

while True:

    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if user_input == "EXIT":

        print(f"======= EXITING =======")

        break

    polarity = TextBlob(user_input).sentiment.polarity

    if polarity > 0.25:

        sentiment_type = "Positive"

        color = Fore.GREEN

    elif polarity < -0.25:

        sentiment_type = "Negative"

        color = Fore.RED

    else:

        sentiment_type = "Neutral"

        color = Fore.YELLOW

    print(f"{color} {sentiment_type} Sentiment Detected! (Polarity: {polarity:.2f}){Style.RESET_ALL}")