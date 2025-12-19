# ===============================
# Imports
# ===============================
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
import sacrebleu
import nltk
import re

nltk.download("punkt")

# ===============================
# BLEU smoothing
# ===============================
smooth = SmoothingFunction().method1

# ===============================
# Model (gpt2 – багшийн жишээнд тааруулсан)
# ===============================
model_name = "gpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer
)

# ===============================
# Helper functions
# ===============================
def clean_text(text: str) -> str:
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s\u0400-\u04FF\u1800-\u18AF\.\,\?\!\-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def extract_answer(full_text: str, prompt: str) -> str:
    if full_text.startswith(prompt):
        full_text = full_text[len(prompt):]
    return clean_text(full_text)

# ===============================
# Evaluation function
# ===============================
def run_eval(prompts, title, references):
    print(f"\n=== {title} ===")
    for i, p in enumerate(prompts):
        gen = generator(
            p,
            max_new_tokens=80,
            truncation=True,
            do_sample=True,
            top_k=50,
            top_p=0.95,
            no_repeat_ngram_size=2,
            pad_token_id=tokenizer.eos_token_id
        )[0]["generated_text"]

        answer = extract_answer(gen, p)

        ref = [clean_text(references[i]).split()]
        hyp = answer.split()

        bleu = sentence_bleu(ref, hyp, smoothing_function=smooth)
        sacre = sacrebleu.corpus_bleu([answer], [[clean_text(references[i])]]).score

        print(f"Prompt {i+1}: BLEU={bleu:.2f} | SacreBLEU={sacre:.2f}")
        print("Answer:", answer[:200], "...\n")

# ===============================
# Prompts
# ===============================
base_prompts = [
    "Монгол хэлний боловсруулалтын ирээдүй ямар байх вэ?",
    "5 жилийн дараа Монгол хэлний боловсруулалт хэрхэн сайжрах вэ?",
    "Монгол хэлний боловсруулалтыг боловсролын салбарт хэрхэн ашиглах вэ?"
]

better_prompts = [
    "Монгол хэлээр, 3 богино өгүүлбэрээр хариул. "
    "Асуулт: Монгол хэлний боловсруулалтын ирээдүй ямар байх вэ?",

    "Монгол хэлээр, 3 суман жагсаалтаар хариул. "
    "Асуулт: 5 жилийн дараа Монгол хэлний боловсруулалт хэрхэн сайжрах вэ?",

    "Монгол хэлээр, боловсролын салбарт ашиглах 3 жишээ бич. "
    "Асуулт: Монгол хэлний боловсруулалтыг боловсролын салбарт хэрхэн ашиглах вэ?"
]

references = [
    "Монгол хэлний боловсруулалт ирээдүйд илүү хөгжиж, олон салбарт ашиглагдана.",
    "Илүү их өгөгдөл, илүү нарийвчлалтай загварууд хөгжиж хэрэглээ нэмэгдэнэ.",
    "Сургалтын контент үүсгэх, автомат үнэлгээ, суралцах туслахад ашиглана."
]

# ===============================
# Run
# ===============================
run_eval(base_prompts, "ҮНДСЭН PROMPT", references)
run_eval(better_prompts, "САЙЖРУУЛСАН PROMPT", references)
