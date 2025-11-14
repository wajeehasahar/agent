from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "google/flan-t5-base"

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_reply(user_query):
    prompt = f"""
You are an AI Support Agent. Your job is to understand the user's problem 
and reply in a helpful, polite support tone.

User Query: {user_query}

AI Support Agent Reply:
"""

    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(
        **inputs,
        max_length=150,
        temperature=0.7
    )

    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Clean the text
    if "AI Support Agent Reply:" in reply:
        reply = reply.split("AI Support Agent Reply:")[1].strip()

    return reply
