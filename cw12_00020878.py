import streamlit as st
from datetime import datetime
import json

st.title("Peer Feedback Survey")

questions = [
    {"id": 1, "text": "When a classmate gives you feedback on your work, how do you usually feel about it?",
     "options": [("Really grateful — it helps me improve", 5),("Generally okay with it", 4),("Mixed feelings — depends on what they say", 3),("A bit uncomfortable, honestly", 2),("I don't really like receiving feedback from peers", 1)]},
    {"id": 2, "text": "How often do you actually go back and make changes after a peer gives you feedback?",
     "options": [("Almost always — I take it seriously", 5),("Usually, if the feedback makes sense to me", 4),("Sometimes, for the bigger things", 3),("Rarely — I mostly stick to my original plan", 2),("Never — I don't change much based on peer feedback", 1)]},
    {"id": 3, "text": "When a friend or classmate asks for your opinion on their work, how confident do you feel giving honest feedback?",
     "options": [("Very confident — I know how to be helpful and kind", 5),("Fairly confident most of the time", 4),("A little unsure — I worry about saying the wrong thing", 3),("Not very confident at all", 2),("I usually avoid it or just say everything is fine", 1)]},
    {"id": 4, "text": "Have you ever learned something genuinely useful about yourself from peer feedback?",
     "options": [("Yes, many times — peers often notice things I miss", 5),("Yes, a few times", 4),("Once or twice, but not often", 3),("Not really", 2),("No, never", 1)]},
    {"id": 5, "text": "How do you feel when you share unfinished work with a classmate for early feedback?",
     "options": [("Totally fine — early feedback is the most useful kind", 5),("A bit nervous but I do it anyway", 4),("Quite uncomfortable — I prefer to share finished work", 3),("I avoid it whenever I can", 2),("I never share work until it is fully done", 1)]},
    {"id": 6, "text": "After getting feedback from a peer, how often do you sit down and think about what they said?",
     "options": [("Always — I reflect carefully before deciding what to do", 5),("Usually — I think it over before making changes", 4),("Sometimes — only if the feedback surprised me", 3),("Rarely — I react quickly and move on", 2),("I don't really think about it much", 1)]},
    {"id": 7, "text": "How much do you feel your skills have actually improved because of peer feedback?",
     "options": [("A lot — I can clearly see the difference it has made", 5),("Quite a bit in certain areas", 4),("A little, but not dramatically", 3),("Honestly, not much", 2),("I don't think peer feedback has helped me improve at all", 1)]},
    {"id": 8, "text": "When you ask a peer for feedback, how specific are you about what you actually need help with?",
     "options": [("Very specific — I always come with clear questions", 5),("Usually clear about what I need", 4),("Somewhat — I have a rough idea but not always", 3),("I usually just say 'tell me what you think'", 2),("I rarely ask for feedback in the first place", 1)]},
    {"id": 9, "text": "How would you describe the feedback you give to your peers — is it helpful?",
     "options": [("Yes — I try to give detailed and constructive comments", 5),("Mostly — I do my best to be useful", 4),("It varies — sometimes better than others", 3),("Probably not very detailed — I tend to keep it brief", 2),("I usually just say something polite and leave it at that", 1)]},
    {"id": 10, "text": "Does the fear of being judged ever stop you from sharing your work with classmates?",
     "options": [("No — I share freely and don't worry about judgment", 5),("Occasionally it crosses my mind but I share anyway", 4),("Sometimes it holds me back a little", 3),("Quite often — I feel self-conscious about my work", 2),("Yes, I avoid sharing because of this", 1)]},
    {"id": 11, "text": "How motivated do you feel to keep working on your skills after a peer feedback session?",
     "options": [("Very motivated — feedback usually energises me", 5),("Generally motivated with a clearer direction", 4),("About the same as before", 3),("Sometimes a bit discouraged, to be honest", 2),("I often feel worse after feedback sessions", 1)]},
    {"id": 12, "text": "Do you ever reach out to a classmate just to swap feedback, without being asked to?",
     "options": [("Yes, regularly — I actively look for feedback opportunities", 5),("Occasionally, when I feel I need a second opinion", 4),("Rarely — I mostly wait for organised sessions", 3),("Almost never on my own initiative", 2),("No, I only do it when it is required", 1)]},
    {"id": 13, "text": "When you and a classmate exchange feedback, does it feel like a fair two-way exchange?",
     "options": [("Yes — we both give and receive equally", 5),("Mostly balanced, with occasional imbalances", 4),("Not always — sometimes one side gives more than the other", 3),("Usually quite one-sided", 2),("It is almost always one-directional", 1)]},
    {"id": 14, "text": "After a feedback conversation, do you set yourself any goals to work on?",
     "options": [("Always — I write down specific things to improve", 5),("Usually at least one clear goal", 4),("Sometimes — loosely in my head", 3),("Rarely — I don't often translate feedback into goals", 2),("No — I don't connect feedback to goal setting", 1)]},
    {"id": 15, "text": "Overall, how satisfied are you with the role peer feedback plays in your learning and growth?",
     "options": [("Very satisfied — it is one of my main ways of improving", 5),("Satisfied — it plays a meaningful role", 4),("Neutral — it exists but I am not sure how much it helps", 3),("Not very satisfied — it rarely makes a difference", 2),("Not satisfied at all — I feel it does more harm than good", 1)]}
]

def get_result(score):
    if score <= 25:
        return "Critical", "Peer feedback feels largely negative or irrelevant to you right now."
    elif score <= 35:
        return "Poor", "You tend to avoid or dismiss peer feedback."
    elif score <= 45:
        return "Low", "Peer feedback doesn't yet play a strong role in your learning."
    elif score <= 55:
        return "Moderate", "You have a functional relationship with peer feedback with room to improvement"
    elif score <= 65:
        return "Good", "You engage with peer feedback in a healthy and productive way."
    else:
        return "Excellent", "You have a truly outstanding relationship with peer feedback."

name = st.text_input("Enter your name")
answers = []
answer_log = []

for q in questions:
    choice = st.radio(q["text"], [opt[0] for opt in q["options"]], key=f"q_{q['id']}", index=None)
    if choice is not None:
        for opt in q["options"]:
            if opt[0] == choice:
                answers.append(opt[1])
                answer_log.append({"question": q["text"], "answer": opt[0], "score": opt[1]})

if st.button("Submit"):
    if not name.strip():
        st.warning("Please enter your name before submitting.")
    elif len(answers) < len(questions):
        st.warning(f"Please answer all questions before submitting. ({len(answers)}/{len(questions)} answered)")
    else:
        score = sum(answers)
        result, comment = get_result(score)

        data = {
            "name": name,
            "completed_at": datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
            "total_score": score,
            "max_score": len(questions) * 5,
            "result": result,
            "comment": comment,
            "answers": answer_log
        }

        json_data = json.dumps(data, indent=2, ensure_ascii=False)

        st.subheader("Result")
        st.write(f"Name: {name}")
        st.write(f"Score: {score}")
        st.write(f"Result: {result}")
        st.info(comment)

        st.download_button(
            label="Download result as JSON",
            data=json_data,
            file_name=f"result_{name}.json",
            mime="application/json"
        )
