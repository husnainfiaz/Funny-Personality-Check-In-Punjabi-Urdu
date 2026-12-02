#!/usr/bin/env python3
"""Punjabi comedy personality game. Runs independently of JARVIS."""
import random
import threading
import subprocess
import shutil
import tempfile
import os
import asyncio
import tkinter as tk
from tkinter import messagebox

QUESTIONS = [
    ("Ki tusi fridge khol ke bhull janda ain ke lain ki aaya si?", "forgetful"),
    ("Ki tusi alarm band karke kehnda ain 'bas panj mint hor'?", "lazy"),
    ("Ki tusi nahaunde hoye imaginary interview dinda ain?", "dreamer"),
    ("Ki tusi WhatsApp te 'typing...' vekh ke detective ban janda ain?", "overthink"),
    ("Ki tusi mehmaan aan te Wi-Fi da password chhupa lainda ain?", "mischief"),
    ("Ki tusi apne hi joke te sab ton pehlan hassda ain?", "funny"),
    ("Ki tusi phone labhda ain jadon phone tere hath vich hunda ae?", "forgetful"),
    ("Ki tusi parhai shuru karan ton pehlan table di safai zaroor karda ain?", "lazy"),
    ("Ki tusi ik message bhej ke das vaar check karda ain jawab aaya ke nahi?", "overthink"),
    ("Ki tusi mirror agge hero wali entry practice kiti ae?", "dreamer"),
    ("Ki tusi dostan nu 'main raste vich aan' kehnda ain jadon ghar hi hunda ain?", "mischief"),
    ("Ki tusi pizza da aakhri slice bachan layi emotional speech dinda ain?", "funny"),
    ("Ki tusi exam ton ik raat pehlan poori zindagi sudharan da plan banaunda ain?", "dreamer"),
    ("Ki tusi YouTube te ik video vekhan ja ke do ghante baad yaad karda ain?", "lazy"),
    ("Ki tusi kise da 'hmm' vekh ke poori kahani bana lainda ain?", "overthink"),
    ("Ki tusi apni hi cheez lukaa ke fer ghar waleyan nu puchhda ain?", "forgetful"),
    ("Ki tusi chaa peende hoye apne aap nu film da hero samajhda ain?", "dreamer"),
    ("Ki tusi group photo vich sab ton pehlan apna chehra check karda ain?", "funny"),
    ("Ki tusi online class vich camera band karke roti kha chukka ain?", "mischief"),
    ("Ki tusi 'kal ton gym' da wada har somvaar karda ain?", "lazy"),
    ("Ki tusi dost di ik line nu poori raat analyze karda ain?", "overthink"),
    ("Ki tusi ghar vich remote labhan layi poora operation chala dinda ain?", "forgetful"),
    ("Ki tusi serious gall vich vi punchline labh lainda ain?", "funny"),
    ("Ki tusi apni future success di speech pehlan hi yaad kar layi ae?", "dreamer"),
]
REACTIONS_YES = [
    "O ho! Teri file taan comedy department vich khul gayi!",
    "Wah ji wah! Eh taan vaddi khabar nikli!",
    "Bas kar yaar, hass hass ke battery low ho jaani ae!",
    "Tere te taan poori film ban sakdi ae!",
    "Shabash! Sach bolan da award tere naam!",
    "Oye hoye! Teri personality vich masala bahut ae!",
]
REACTIONS_NO = [
    "Achha ji? Camera taan kujh hor kehnda ae!",
    "Theek ae, ajj layi teri gall mann lainde aan!",
    "Oye hoye, fer tu taan shareef nikleya!",
    "Na na, eh jawab vi note ho gaya ae!",
    "Koi gall nahi, agla sawaal hor khatarnak ae!",
    "Chal fer, tera raaz hale safe ae!",
]
RESULTS = {
 "lazy": ("SUSTI DA CEO", "Tera talent ae kam nu kal te pauna. Kal vi kehnda ae: main kal aawanga!"),
 "overthink": ("OVERTHINKING DA BADSHAH", "Ik 'hmm' ton tu 12 episode di suspense series bana lainda ain!"),
 "funny": ("COMEDY DA SULTAN", "Tere naal serious meeting vi stand-up show ban jandi ae!"),
 "dreamer": ("FILMI HERO NUMBER ONE", "Teri zindagi da trailer Hollywood ton vi vadda ae!"),
 "forgetful": ("BHULLAKKAR PROFESSOR", "Tu password yaad rakhda ain, par phone kithe rakheya bhull janda ain!"),
 "mischief": ("SHARARTAN DA CHAIRMAN", "Tere dost tenu pyaar vi karde ne te thoda darrde vi ne!"),
}
BONUS = [
 "Special report: Tere dimagh vich 47 tabs khulliyan ne, te music kise hor tab ton wajj reha ae!",
 "Warning: Teri comedy level nu sambhalan layi extra RAM chahidi ae!",
 "Tere andar ik hero, ik joker, te ik bhukha banda ikatthe rehnde ne!",
 "Result certified by: International Chaa te Samosa Research Center!",
 "Ajj da award: Gold Medal in 'Mainu Sab Pata Ae'!",
]
BG="#0b1220"; PANEL="#14233a"; CYAN="#39d5f4"; WHITE="#edf6ff"

class Game:
    def __init__(self, root):
        self.root=root; root.title("JARVIS | Punjabi Comedy Test")
        root.geometry("790x580"); root.minsize(560,460); root.configure(bg=BG)
        self.voice=tk.BooleanVar(value=False)
        tk.Label(root,text="😂 PUNJABI COMEDY JARVIS 😂",font=("DejaVu Sans",22,"bold"),bg=BG,fg=CYAN).pack(pady=(24,8))
        tk.Label(root,text="Har game vich nave sawaal, nave joke!",font=("DejaVu Sans",12),bg=BG,fg="#a8bdd2").pack()
        self.progress=tk.Label(root,text="",font=("DejaVu Sans",12,"bold"),bg=BG,fg="#a8bdd2"); self.progress.pack(pady=20)
        self.question=tk.Label(root,text="",font=("DejaVu Sans",18,"bold"),bg=PANEL,fg=WHITE,wraplength=650,justify="center",padx=22,pady=36)
        self.question.pack(fill="x",padx=24)
        self.reaction=tk.Label(root,text="",font=("DejaVu Sans",12),bg=BG,fg="#f5c86b",wraplength=650); self.reaction.pack(pady=15)
        self.controls=tk.Frame(root,bg=BG); self.controls.pack(pady=6)
        self.yes=tk.Button(self.controls,text="😂 HAAN",command=lambda:self.answer(True),bg="#10a886",fg="white",font=("DejaVu Sans",13,"bold"),width=12,pady=10)
        self.yes.pack(side="left",padx=10)
        self.no=tk.Button(self.controls,text="😎 NAHI",command=lambda:self.answer(False),bg="#bb4867",fg="white",font=("DejaVu Sans",13,"bold"),width=12,pady=10)
        self.no.pack(side="left",padx=10)
        self.again=tk.Button(root,text="🔄 PHIR KHELO",command=self.start,bg=CYAN,fg="#091321",font=("DejaVu Sans",12,"bold"),pady=8)
        tk.Checkbutton(root,text="🔊 JARVIS bole (internet required)",variable=self.voice,bg=BG,fg=WHITE,selectcolor=PANEL,activebackground=BG,activeforeground=WHITE).pack(side="bottom",pady=18)
        self.round_id=0; self.start()

    def speak(self,text):
        if not self.voice.get(): return
        rid=self.round_id
        def worker():
            try:
                import edge_tts
                voice=os.environ.get("JARVIS_VOICE","en-US-AriaNeural")
                async def make(path):
                    await edge_tts.Communicate(text,voice).save(path)
                with tempfile.TemporaryDirectory() as folder:
                    path=os.path.join(folder,"speech.mp3")
                    asyncio.run(make(path))
                    if rid != self.round_id: return
                    player=shutil.which("ffplay")
                    if player:
                        subprocess.run([player,"-nodisp","-autoexit","-loglevel","quiet",path],timeout=35)
            except Exception as exc:
                print("Voice error:",exc)
        threading.Thread(target=worker,daemon=True).start()

    def start(self):
        self.round_id+=1
        self.questions=random.sample(QUESTIONS,8)
        self.index=0; self.scores={key:0 for key in RESULTS}
        self.yes.pack(side="left",padx=10); self.no.pack(side="left",padx=10)
        self.again.pack_forget(); self.reaction.config(text="")
        self.show_question()

    def show_question(self):
        question,cat=self.questions[self.index]
        self.progress.config(text=f"Sawaal {self.index+1} / {len(self.questions)}")
        self.question.config(text=question)
        self.speak(question)

    def answer(self,yes):
        if self.index>=len(self.questions): return
        cat=self.questions[self.index][1]
        if yes: self.scores[cat]+=2
        reaction=random.choice(REACTIONS_YES if yes else REACTIONS_NO)
        self.reaction.config(text=reaction)
        self.index+=1
        if self.index==len(self.questions):
            self.root.after(450,self.finish)
        else:
            self.root.after(450,self.show_question)

    def finish(self):
        top=max(self.scores.values())
        winners=[cat for cat,val in self.scores.items() if val==top]
        cat=random.choice(winners)
        name,desc=RESULTS[cat]
        extra=random.choice(BONUS)
        self.progress.config(text="🏆 TERI FUNNY PERSONALITY 🏆")
        self.question.config(text=f"{name}\n\n{desc}")
        self.reaction.config(text=extra)
        self.yes.pack_forget(); self.no.pack_forget()
        self.again.pack(pady=10)
        self.speak(f"Tera result ae! {name}. {desc} {extra}")

if __name__=="__main__":
    root=tk.Tk(); Game(root); root.mainloop()
