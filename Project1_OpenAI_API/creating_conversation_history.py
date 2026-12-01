#!/usr/bin/env python3
# The examples mentioned in this code are inspired from DataCamp's track for Forward Deployed Engineers

import os
from openai import OpenAI  # https://developers.openai.com/api/reference/python

# Use case 1:
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

messages = [
    {"role": "system", "content": "You are a helpful math tutor that speaks concisely."},
    {"role": "user", "content": "Explain what pi is."}
]

# Send the chat messages to the model
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    max_completion_tokens=100
)

# Extract the assistant message from the response
assistant_dict = {"role": "assistant", "content": "Pi is 3.14."}

# Add assistant_dict to the messages dictionary
messages.append(assistant_dict)
print(messages)


# Use case 2:
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

messages = [{"role": "system",
             "content": "You are a helpful math tutor that speaks concisely."}]
user_msgs = ["Explain what pi is.", "Summarize this in two bullet points."]

# Loop over the user questions
for q in user_msgs:
    print("User: ", q)

    # Create a dictionary for the user message from q and append to messages
    user_dict = {"role": "user", "content": q}
    messages.append(user_dict)

    # Create the API request
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        max_completion_tokens=100
    )

    # Append the assistant's message to messages
    assistant_dict = {"role": "assistant",
                      "content": response.choices[0].message.content}
    messages.append(assistant_dict)
    print("Assistant: ", response.choices[0].message.content, "\n")


# User:  Explain what pi is.
# Assistant:  Pi (π) is a mathematical constant that represents the ratio of a circle's circumference to its diameter. Its approximate value is 3.14159, but it is an irrational number, meaning it has an infinite number of decimal places without repeating. Pi is commonly used in geometry, trigonometry, and calculus, particularly in calculations involving circles and spherical shapes.

# User:  Summarize this in two bullet points.
# Assistant:  - Pi (π) is the ratio of a circle's circumference to its diameter, approximately equal to 3.14159.
# - It is an irrational number with infinite decimal places and is widely used in geometry and calculus.


# Use case 3: Planning a trip to Paris


# Use case 4: Enriching Stock Market Data Using Open API


# Personalized Language Tutor
