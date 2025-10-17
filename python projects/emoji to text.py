import demoji

text = "Sure! Here’s a paragraph using only emojis: 🌞🌻🏞️✨😊🎉🍃🍂🌼🌊🚴‍♂️🌅🍉🍦🥳💖"


res = demoji.findall(text)
print(res)